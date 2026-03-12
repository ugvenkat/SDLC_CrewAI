"""
Task Factory for SDLC CrewAI Pipeline
Creates and configures all CrewAI tasks from YAML definitions
"""
import yaml
from pathlib import Path
from typing import Optional
from loguru import logger
from crewai import Agent, Task

from models.base_models import PipelineConfig


class TaskFactory:
    """Factory class for creating SDLC pipeline tasks."""

    def __init__(self, config_path: str = "config/tasks.yaml"):
        self.config_path = config_path
        self.tasks_config = self._load_config()

    def _load_config(self) -> dict:
        """Load task configurations from YAML file."""
        path = Path(self.config_path)
        if not path.exists():
            raise FileNotFoundError(f"Task config not found: {self.config_path}")

        with open(path, "r") as f:
            config = yaml.safe_load(f)

        logger.info(f"Loaded {len(config)} task configurations from {self.config_path}")
        return config

    def _format_description(self, task_name: str, **kwargs) -> str:
        """Format task description with variable substitution."""
        config = self.tasks_config[task_name]
        description = config["description"]
        try:
            return description.format(**kwargs)
        except KeyError as e:
            logger.warning(f"Missing variable {e} in task {task_name} description")
            return description

    def _get_output_file(self, task_name: str) -> Optional[str]:
        """Get output file path for a task."""
        config = self.tasks_config.get(task_name, {})
        return config.get("output_file")

    def _get_expected_output(self, task_name: str) -> str:
        """Get expected output description for a task."""
        config = self.tasks_config.get(task_name, {})
        return config.get("expected_output", "Detailed output as specified in the task description.")

    def create_requirements_task(self, agent: Agent, requirements_text: str) -> Task:
        """Create requirements analysis task."""
        return Task(
            description=self._format_description(
                "requirements_task",
                requirements_text=requirements_text,
            ),
            expected_output=self._get_expected_output("requirements_task"),
            agent=agent,
            output_file=self._get_output_file("requirements_task"),
        )

    def create_user_story_task(
        self, agent: Agent, jira_csv_content: str, context: Optional[list] = None
    ) -> Task:
        """Create technical user story task."""
        task = Task(
            description=self._format_description(
                "user_story_task",
                jira_csv_content=jira_csv_content,
            ),
            expected_output=self._get_expected_output("user_story_task"),
            agent=agent,
            output_file=self._get_output_file("user_story_task"),
        )
        if context:
            task.context = context
        return task

    def create_jira_import_task(
        self,
        agent: Agent,
        jira_csv_content: str,
        jira_url: str,
        jira_project_key: str,
        context: Optional[list] = None,
    ) -> Task:
        """Create Jira import task."""
        task = Task(
            description=self._format_description(
                "jira_import_task",
                jira_csv_content=jira_csv_content,
                jira_url=jira_url or "https://your-org.atlassian.net",
                jira_project_key=jira_project_key,
            ),
            expected_output=self._get_expected_output("jira_import_task"),
            agent=agent,
            output_file=self._get_output_file("jira_import_task"),
        )
        if context:
            task.context = context
        return task

    def create_architecture_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create architecture design task."""
        return Task(
            description=self._format_description(
                "architecture_task",
                requirements_text=requirements_text,
                database_type=config.database_type.value,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
            ),
            expected_output=self._get_expected_output("architecture_task"),
            agent=agent,
            output_file=self._get_output_file("architecture_task"),
        )

    def create_database_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create database design task."""
        return Task(
            description=self._format_description(
                "database_task",
                requirements_text=requirements_text,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("database_task"),
            agent=agent,
            output_file=self._get_output_file("database_task"),
        )

    def create_frontend_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create frontend architecture task."""
        return Task(
            description=self._format_description(
                "frontend_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
            ),
            expected_output=self._get_expected_output("frontend_task"),
            agent=agent,
            output_file=self._get_output_file("frontend_task"),
        )

    def create_backend_domain_task(self, agent, config, requirements_text):
        """Backend Domain layer task."""
        return Task(description=self._format_description("backend_domain_task",
            requirements_text=requirements_text, backend_type=config.backend_type.value,
            database_type=config.database_type.value),
            expected_output=self._get_expected_output("backend_domain_task"),
            agent=agent, output_file=self._get_output_file("backend_domain_task"))

    def create_backend_application_task(self, agent, config, requirements_text):
        """Backend Application layer task."""
        return Task(description=self._format_description("backend_application_task",
            requirements_text=requirements_text, backend_type=config.backend_type.value,
            database_type=config.database_type.value),
            expected_output=self._get_expected_output("backend_application_task"),
            agent=agent, output_file=self._get_output_file("backend_application_task"))

    def create_backend_infrastructure_task(self, agent, config, requirements_text):
        """Backend Infrastructure layer task."""
        return Task(description=self._format_description("backend_infrastructure_task",
            requirements_text=requirements_text, backend_type=config.backend_type.value,
            database_type=config.database_type.value),
            expected_output=self._get_expected_output("backend_infrastructure_task"),
            agent=agent, output_file=self._get_output_file("backend_infrastructure_task"))

    def create_backend_api_layer_task(self, agent, config, requirements_text):
        """Backend API layer task."""
        return Task(description=self._format_description("backend_api_layer_task",
            requirements_text=requirements_text, backend_type=config.backend_type.value,
            database_type=config.database_type.value),
            expected_output=self._get_expected_output("backend_api_layer_task"),
            agent=agent, output_file=self._get_output_file("backend_api_layer_task"))

    def create_integration_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create integration design task."""
        return Task(
            description=self._format_description(
                "integration_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("integration_task"),
            agent=agent,
            output_file=self._get_output_file("integration_task"),
        )

    def create_test_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create test strategy task."""
        return Task(
            description=self._format_description(
                "test_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("test_task"),
            agent=agent,
            output_file=self._get_output_file("test_task"),
        )

    def create_security_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create security analysis task."""
        return Task(
            description=self._format_description(
                "security_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("security_task"),
            agent=agent,
            output_file=self._get_output_file("security_task"),
        )

    def create_performance_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create performance engineering task."""
        return Task(
            description=self._format_description(
                "performance_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("performance_task"),
            agent=agent,
            output_file=self._get_output_file("performance_task"),
        )

    def create_code_review_task(
        self, agent: Agent, architecture_summary: str
    ) -> Task:
        """Create code review task."""
        return Task(
            description=self._format_description(
                "code_review_task",
                architecture_summary=architecture_summary,
            ),
            expected_output=self._get_expected_output("code_review_task"),
            agent=agent,
            output_file=self._get_output_file("code_review_task"),
        )

    def create_bug_fix_task(
        self, agent: Agent, code_review_findings: str
    ) -> Task:
        """Create bug fix task."""
        return Task(
            description=self._format_description(
                "bug_fix_task",
                code_review_findings=code_review_findings,
            ),
            expected_output=self._get_expected_output("bug_fix_task"),
            agent=agent,
            output_file=self._get_output_file("bug_fix_task"),
        )

    def create_refactor_task(
        self, agent: Agent, architecture_summary: str
    ) -> Task:
        """Create refactoring task."""
        return Task(
            description=self._format_description(
                "refactor_task",
                architecture_summary=architecture_summary,
            ),
            expected_output=self._get_expected_output("refactor_task"),
            agent=agent,
            output_file=self._get_output_file("refactor_task"),
        )

    def create_devops_task(
        self, agent: Agent, config: PipelineConfig
    ) -> Task:
        """Create DevOps pipeline task."""
        return Task(
            description=self._format_description(
                "devops_task",
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("devops_task"),
            agent=agent,
            output_file=self._get_output_file("devops_task"),
        )

    def create_documentation_task(
        self, agent: Agent, config: PipelineConfig, requirements_text: str
    ) -> Task:
        """Create documentation task."""
        return Task(
            description=self._format_description(
                "documentation_task",
                requirements_text=requirements_text,
                frontend_type=config.frontend_type.value,
                backend_type=config.backend_type.value,
                database_type=config.database_type.value,
            ),
            expected_output=self._get_expected_output("documentation_task"),
            agent=agent,
            output_file=self._get_output_file("documentation_task"),
        )
