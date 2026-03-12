"""
Jira Integration Tool for SDLC CrewAI Pipeline
Handles creating epics, stories, and tasks in Jira via REST API
"""
import os
import json
import csv
import io
from typing import Optional, List, Dict, Any
from loguru import logger

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

from crewai.tools import BaseTool
from pydantic import Field


class JiraImportTool(BaseTool):
    """Tool to import user stories into Jira via REST API."""

    name: str = "Jira Import Tool"
    description: str = (
        "Imports user stories, epics, and tasks into Jira. "
        "Input should be a JSON string with 'csv_content' key containing the stories CSV. "
        "Returns import status report."
    )

    jira_url: Optional[str] = Field(default=None)
    jira_username: Optional[str] = Field(default=None)
    jira_api_token: Optional[str] = Field(default=None)
    jira_project_key: str = Field(default="SDLC")

    def model_post_init(self, __context: Any) -> None:
        """Initialize Jira credentials from environment."""
        self.jira_url = os.getenv("JIRA_URL")
        self.jira_username = os.getenv("JIRA_USERNAME")
        self.jira_api_token = os.getenv("JIRA_API_TOKEN")
        self.jira_project_key = os.getenv("JIRA_PROJECT_KEY", "SDLC")

    def _run(self, input_data: str) -> str:
        """Execute Jira import."""
        try:
            # Parse input
            if isinstance(input_data, str):
                try:
                    data = json.loads(input_data)
                    csv_content = data.get("csv_content", input_data)
                except json.JSONDecodeError:
                    csv_content = input_data
            else:
                csv_content = str(input_data)

            # Check if Jira is configured
            if not self._is_jira_configured():
                return self._generate_mock_import_report(csv_content)

            # Perform actual import
            return self._perform_jira_import(csv_content)

        except Exception as e:
            logger.error(f"Jira import tool error: {e}")
            return f"Jira Import Tool Error: {str(e)}\n\nGenerating offline import manifest instead.\n\n{self._generate_mock_import_report(csv_content if 'csv_content' in locals() else '')}"

    def _is_jira_configured(self) -> bool:
        """Check if Jira credentials are configured."""
        return bool(
            self.jira_url
            and self.jira_username
            and self.jira_api_token
            and "your_" not in (self.jira_api_token or "")
            and REQUESTS_AVAILABLE
        )

    def _perform_jira_import(self, csv_content: str) -> str:
        """Perform actual Jira API import."""
        stories = self._parse_csv(csv_content)
        results = []
        created_epics = {}

        auth = (self.jira_username, self.jira_api_token)
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        base_url = f"{self.jira_url}/rest/api/3"

        for story in stories:
            try:
                epic_name = story.get("Epic", "General")

                # Create epic if not exists
                if epic_name not in created_epics:
                    epic_result = self._create_jira_issue(
                        base_url, auth, headers,
                        issue_type="Epic",
                        summary=epic_name,
                        description=f"Epic: {epic_name}",
                    )
                    if epic_result:
                        created_epics[epic_name] = epic_result.get("key")
                        results.append(f"✅ Created Epic: {created_epics[epic_name]} - {epic_name}")

                # Create story
                story_result = self._create_jira_issue(
                    base_url, auth, headers,
                    issue_type="Story",
                    summary=story.get("Story_Title", ""),
                    description=self._format_story_description(story),
                    priority=story.get("Priority", "Medium"),
                    labels=story.get("Labels", "").split(","),
                    story_points=int(story.get("Story_Points", 3)),
                    epic_key=created_epics.get(epic_name),
                )
                if story_result:
                    results.append(
                        f"✅ Created Story: {story_result.get('key')} - {story.get('Story_Title')}"
                    )

            except Exception as e:
                results.append(f"❌ Failed: {story.get('Story_Title', 'Unknown')} - {str(e)}")

        return f"## Jira Import Results\n\n" + "\n".join(results)

    def _create_jira_issue(
        self,
        base_url: str,
        auth: tuple,
        headers: dict,
        issue_type: str,
        summary: str,
        description: str,
        priority: str = "Medium",
        labels: List[str] = None,
        story_points: int = 3,
        epic_key: Optional[str] = None,
    ) -> Optional[Dict]:
        """Create a single Jira issue."""
        payload = {
            "fields": {
                "project": {"key": self.jira_project_key},
                "summary": summary,
                "description": {
                    "type": "doc",
                    "version": 1,
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [{"type": "text", "text": description}]
                        }
                    ]
                },
                "issuetype": {"name": issue_type},
                "priority": {"name": priority},
                "labels": [l.strip() for l in (labels or []) if l.strip()],
                "story_points": story_points,
            }
        }

        if epic_key and issue_type == "Story":
            payload["fields"]["customfield_10014"] = epic_key

        response = requests.post(
            f"{base_url}/issue",
            auth=auth,
            headers=headers,
            json=payload,
            timeout=30,
        )

        if response.status_code in (200, 201):
            return response.json()
        else:
            logger.warning(f"Jira API error {response.status_code}: {response.text}")
            return None

    def _parse_csv(self, csv_content: str) -> List[Dict[str, str]]:
        """Parse CSV content into list of dictionaries."""
        reader = csv.DictReader(io.StringIO(csv_content))
        return list(reader)

    def _format_story_description(self, story: Dict[str, str]) -> str:
        """Format story description for Jira."""
        parts = [
            f"**User Story:** {story.get('User_Story', '')}",
            f"\n**Acceptance Criteria:**",
        ]
        criteria = story.get("Acceptance_Criteria", "").split("|")
        for i, criterion in enumerate(criteria, 1):
            if criterion.strip():
                parts.append(f"{i}. {criterion.strip()}")

        return "\n".join(parts)

    def _generate_mock_import_report(self, csv_content: str) -> str:
        """Generate a mock Jira import manifest when API is unavailable."""
        report_lines = [
            "# Jira Import Manifest (Offline Mode)",
            "",
            "> Note: Jira API credentials not configured or unavailable.",
            "> This is a simulated import manifest showing what would be created.",
            "",
            "## Import Summary",
            "",
        ]

        try:
            stories = self._parse_csv(csv_content)
            epics = {}
            for story in stories:
                epic = story.get("Epic", "General")
                if epic not in epics:
                    epics[epic] = []
                epics[epic].append(story)

            report_lines.append(f"- **Total Epics:** {len(epics)}")
            report_lines.append(f"- **Total Stories:** {len(stories)}")
            report_lines.append(f"- **Project Key:** {self.jira_project_key}")
            report_lines.append("")
            report_lines.append("## Epics and Stories")
            report_lines.append("")

            for epic_name, epic_stories in epics.items():
                report_lines.append(f"### Epic: {epic_name}")
                report_lines.append(f"*Would create Epic issue in Jira*")
                report_lines.append("")
                for story in epic_stories:
                    report_lines.append(f"#### Story: {story.get('Story_ID')} - {story.get('Story_Title')}")
                    report_lines.append(f"- **Priority:** {story.get('Priority')}")
                    report_lines.append(f"- **Story Points:** {story.get('Story_Points')}")
                    report_lines.append(f"- **Sprint:** {story.get('Sprint')}")
                    report_lines.append(f"- **Labels:** {story.get('Labels')}")
                    report_lines.append(f"- **User Story:** {story.get('User_Story')}")
                    report_lines.append("")

        except Exception as e:
            report_lines.append(f"*Could not parse CSV: {str(e)}*")
            report_lines.append("")
            report_lines.append("**Raw CSV Content (first 500 chars):**")
            report_lines.append(f"```\n{csv_content[:500]}\n```")

        report_lines.extend([
            "",
            "## To Enable Actual Jira Import",
            "",
            "Configure the following in your `.env` file:",
            "```",
            "JIRA_URL=https://your-org.atlassian.net",
            "JIRA_USERNAME=your_email@example.com",
            "JIRA_API_TOKEN=your_api_token",
            "JIRA_PROJECT_KEY=YOUR_PROJECT",
            "```",
        ])

        return "\n".join(report_lines)
