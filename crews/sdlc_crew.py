"""
SDLC Crew Orchestrator
Manages the full Software Development Life Cycle pipeline using CrewAI
"""
import time
import traceback
from pathlib import Path
from typing import Optional, List
from loguru import logger
from crewai import Crew, Process

from agents.agent_factory import AgentFactory
from crews.task_factory import TaskFactory
from models.base_models import PipelineConfig, PipelineResult, AgentResult
from utils.file_utils import (
    read_requirements_file,
    write_output_file,
    create_project_structure,
    ensure_directory,
)


class SDLCCrew:
    """
    Enterprise SDLC Pipeline using CrewAI.
    Orchestrates all agents through the complete software development lifecycle.
    """

    def __init__(self, config: PipelineConfig, model: str = "claude-sonnet-4-20250514"):
        self.config = config
        self.model = model
        self.agent_factory = AgentFactory(model=model)
        self.task_factory = TaskFactory()
        self.requirements_text = ""
        self.pipeline_result = PipelineResult(
            pipeline_name="SDLC CrewAI Enterprise Pipeline",
            status="pending",
        )

        # Ensure all output directories exist
        create_project_structure(".")

    def _read_requirements(self) -> str:
        """Read and return the requirements text."""
        if not self.requirements_text:
            self.requirements_text = read_requirements_file(self.config.requirements_file)
            logger.info(f"Requirements loaded: {len(self.requirements_text)} characters")
        return self.requirements_text

    def _run_single_agent_crew(
        self,
        agent_name: str,
        task,
        pipeline_start_time: float,
    ) -> AgentResult:
        """Run a single agent task and capture results."""
        start_time = time.time()
        logger.info(f"🚀 Starting Agent: {agent_name}")

        try:
            crew = Crew(
                agents=[task.agent],
                tasks=[task],
                process=Process.sequential,
                verbose=self.config.verbose,
            )

            output = crew.kickoff()
            execution_time = time.time() - start_time

            # Extract output content
            if hasattr(output, "raw"):
                content = output.raw
            else:
                content = str(output)

            result = AgentResult(
                agent_name=agent_name,
                task_name=task.description[:100] + "...",
                status="success",
                output_file=task.output_file,
                content_preview=content[:500] if content else None,
                execution_time_seconds=round(execution_time, 2),
            )

            logger.success(f"✅ Completed Agent: {agent_name} in {execution_time:.1f}s")
            return result, content

        except Exception as e:
            execution_time = time.time() - start_time
            error_msg = f"{type(e).__name__}: {str(e)}"
            logger.error(f"❌ Agent {agent_name} failed: {error_msg}")
            logger.debug(traceback.format_exc())

            result = AgentResult(
                agent_name=agent_name,
                task_name=task.description[:100] + "...",
                status="failed",
                error=error_msg,
                execution_time_seconds=round(execution_time, 2),
            )
            return result, ""

    def run_phase_1_requirements(self) -> str:
        """Phase 1: Requirements Analysis → Jira CSV"""
        logger.info("=" * 60)
        logger.info("PHASE 1: Requirements Analysis")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()

        agent = self.agent_factory.create_requirements_agent()
        task = self.task_factory.create_requirements_task(agent, requirements_text)

        result, content = self._run_single_agent_crew("Requirements Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_2_user_stories(self, jira_csv_content: str) -> str:
        """Phase 2: Technical User Stories with Gherkin"""
        logger.info("=" * 60)
        logger.info("PHASE 2: User Story Elaboration")
        logger.info("=" * 60)

        agent = self.agent_factory.create_user_story_agent()
        task = self.task_factory.create_user_story_task(agent, jira_csv_content)

        result, content = self._run_single_agent_crew("User Story Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_3_jira_import(self, jira_csv_content: str) -> str:
        """Phase 3: Jira Import"""
        logger.info("=" * 60)
        logger.info("PHASE 3: Jira Import")
        logger.info("=" * 60)

        agent = self.agent_factory.create_jira_agent()
        task = self.task_factory.create_jira_import_task(
            agent=agent,
            jira_csv_content=jira_csv_content,
            jira_url=self.config.jira_url or "https://your-org.atlassian.net",
            jira_project_key=self.config.jira_project_key,
        )

        result, content = self._run_single_agent_crew("Jira Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
        else:
            self.pipeline_result.failed_agents += 1
        return content

    def run_phase_4_architecture(self) -> str:
        """Phase 4: High-Level Architecture Design"""
        logger.info("=" * 60)
        logger.info("PHASE 4: Architecture Design")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_architecture_agent()
        task = self.task_factory.create_architecture_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Architecture Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_5_database(self) -> str:
        """Phase 5: Database Design"""
        logger.info("=" * 60)
        logger.info(f"PHASE 5: Database Design ({self.config.database_type.value})")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_database_agent()
        task = self.task_factory.create_database_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Database Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_6_frontend(self) -> str:
        """Phase 6: Frontend Architecture"""
        logger.info("=" * 60)
        logger.info(f"PHASE 6: Frontend Architecture ({self.config.frontend_type.value})")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_frontend_agent()
        task = self.task_factory.create_frontend_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Frontend Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def _run_backend_phase(self, label, agent_method, task_method, agent_name):
        """Helper: run one backend layer phase."""
        logger.info("=" * 60)
        logger.info(f"BACKEND PHASE: {label} ({self.config.backend_type.value})")
        logger.info("=" * 60)
        requirements_text = self._read_requirements()
        agent = getattr(self.agent_factory, agent_method)()
        task = getattr(self.task_factory, task_method)(agent, self.config, requirements_text)
        result, content = self._run_single_agent_crew(agent_name, task, time.time())
        self.pipeline_result.agent_results.append(result)
        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_7a_backend_domain(self) -> str:
        """Phase 7a: Backend Domain Layer"""
        return self._run_backend_phase("Domain Layer",
            "create_backend_domain_agent", "create_backend_domain_task", "Backend Domain Agent")

    def run_phase_7b_backend_application(self) -> str:
        """Phase 7b: Backend Application Layer"""
        return self._run_backend_phase("Application Layer",
            "create_backend_application_agent", "create_backend_application_task", "Backend Application Agent")

    def run_phase_7c_backend_infrastructure(self) -> str:
        """Phase 7c: Backend Infrastructure Layer"""
        return self._run_backend_phase("Infrastructure Layer",
            "create_backend_infrastructure_agent", "create_backend_infrastructure_task", "Backend Infrastructure Agent")

    def run_phase_7d_backend_api_layer(self) -> str:
        """Phase 7d: Backend API Layer"""
        return self._run_backend_phase("API Layer",
            "create_backend_api_layer_agent", "create_backend_api_layer_task", "Backend API Layer Agent")

    def run_phase_8_integration(self) -> str:
        """Phase 8: Integration Design"""
        logger.info("=" * 60)
        logger.info("PHASE 8: Integration Design")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_integration_agent()
        task = self.task_factory.create_integration_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Integration Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_9_testing(self) -> str:
        """Phase 9: Test Strategy"""
        logger.info("=" * 60)
        logger.info("PHASE 9: Test Strategy")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_test_agent()
        task = self.task_factory.create_test_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Test Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_10_security(self) -> str:
        """Phase 10: Security Analysis"""
        logger.info("=" * 60)
        logger.info("PHASE 10: Security Analysis")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_security_agent()
        task = self.task_factory.create_security_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Security Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_11_performance(self) -> str:
        """Phase 11: Performance Engineering"""
        logger.info("=" * 60)
        logger.info("PHASE 11: Performance Engineering")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_performance_agent()
        task = self.task_factory.create_performance_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Performance Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_12_code_review(self, architecture_summary: str) -> str:
        """Phase 12: Code Review"""
        logger.info("=" * 60)
        logger.info("PHASE 12: Code Review")
        logger.info("=" * 60)

        agent = self.agent_factory.create_code_review_agent()
        task = self.task_factory.create_code_review_task(agent, architecture_summary)

        result, content = self._run_single_agent_crew("Code Review Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_13_bug_fix(self, code_review_findings: str) -> str:
        """Phase 13: Bug Fix"""
        logger.info("=" * 60)
        logger.info("PHASE 13: Bug Fix")
        logger.info("=" * 60)

        agent = self.agent_factory.create_bug_fix_agent()
        task = self.task_factory.create_bug_fix_task(agent, code_review_findings)

        result, content = self._run_single_agent_crew("Bug Fix Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_14_refactor(self, architecture_summary: str) -> str:
        """Phase 14: Refactoring"""
        logger.info("=" * 60)
        logger.info("PHASE 14: Code Refactoring")
        logger.info("=" * 60)

        agent = self.agent_factory.create_refactor_agent()
        task = self.task_factory.create_refactor_task(agent, architecture_summary)

        result, content = self._run_single_agent_crew("Refactor Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_15_devops(self) -> str:
        """Phase 15: DevOps Pipeline"""
        logger.info("=" * 60)
        logger.info("PHASE 15: DevOps Pipeline Design")
        logger.info("=" * 60)

        agent = self.agent_factory.create_devops_agent()
        task = self.task_factory.create_devops_task(agent, self.config)

        result, content = self._run_single_agent_crew("DevOps Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def run_phase_16_documentation(self) -> str:
        """Phase 16: Technical Documentation"""
        logger.info("=" * 60)
        logger.info("PHASE 16: Technical Documentation")
        logger.info("=" * 60)

        requirements_text = self._read_requirements()
        agent = self.agent_factory.create_documentation_agent()
        task = self.task_factory.create_documentation_task(agent, self.config, requirements_text)

        result, content = self._run_single_agent_crew("Documentation Agent", task, time.time())
        self.pipeline_result.agent_results.append(result)

        if result.status == "success":
            self.pipeline_result.successful_agents += 1
            return content
        else:
            self.pipeline_result.failed_agents += 1
            return ""

    def generate_pipeline_report(self, total_start_time: float) -> str:
        """Generate a final pipeline execution report."""
        total_time = time.time() - total_start_time
        self.pipeline_result.total_execution_time_seconds = round(total_time, 2)
        self.pipeline_result.total_agents = len(self.pipeline_result.agent_results)

        # Determine overall status
        if self.pipeline_result.failed_agents == 0:
            self.pipeline_result.status = "success"
        elif self.pipeline_result.successful_agents > 0:
            self.pipeline_result.status = "partial"
        else:
            self.pipeline_result.status = "failed"

        report_lines = [
            "# SDLC CrewAI Pipeline - Execution Report",
            "",
            f"## Summary",
            f"- **Status:** {self.pipeline_result.status.upper()}",
            f"- **Total Agents:** {self.pipeline_result.total_agents}",
            f"- **Successful:** {self.pipeline_result.successful_agents}",
            f"- **Failed:** {self.pipeline_result.failed_agents}",
            f"- **Total Time:** {total_time:.1f} seconds",
            f"- **Technology Stack:**",
            f"  - Database: {self.config.database_type.value}",
            f"  - Frontend: {self.config.frontend_type.value}",
            f"  - Backend: {self.config.backend_type.value}",
            "",
            "## Agent Execution Details",
            "",
            "| Agent | Status | Time (s) | Output File |",
            "|-------|--------|----------|-------------|",
        ]

        for result in self.pipeline_result.agent_results:
            status_icon = "✅" if result.status == "success" else "❌"
            output_file = result.output_file or "N/A"
            report_lines.append(
                f"| {result.agent_name} | {status_icon} {result.status} | "
                f"{result.execution_time_seconds} | `{output_file}` |"
            )

        # Failed agents section
        failed = [r for r in self.pipeline_result.agent_results if r.status == "failed"]
        if failed:
            report_lines.extend(["", "## Failed Agents", ""])
            for result in failed:
                report_lines.extend([
                    f"### {result.agent_name}",
                    f"- **Error:** {result.error}",
                    "",
                ])

        report_lines.extend([
            "",
            "## Output Artifacts",
            "",
            "All generated artifacts are located in the `outputs/` directory:",
            "```",
            "outputs/",
            "├── jira/           # Requirements CSV, Technical Stories, Jira Import Report",
            "├── architecture/   # High-Level Architecture Document",
            "├── database/       # Database Schema and DDL Scripts",
            "├── frontend/       # Frontend Architecture and Components",
            "├── backend/        # Backend API Implementation",
            "├── integration/    # Integration Design Document",
            "├── tests/          # Test Strategy and Test Cases",
            "├── security/       # Security Guide and OWASP Analysis",
            "├── performance/    # Performance Engineering Guide",
            "├── devops/         # CI/CD Pipeline and Infrastructure",
            "└── documentation/  # Complete Technical Documentation",
            "",
            "reports/",
            "├── code_review_report.md",
            "├── bug_fix_report.md",
            "└── refactor_report.md",
            "```",
        ])

        return "\n".join(report_lines)

    def run_full_pipeline(self) -> PipelineResult:
        """
        Execute the complete SDLC pipeline.
        Runs all 16 phases sequentially with error isolation.
        """
        total_start_time = time.time()

        logger.info("🏗️  SDLC CrewAI Enterprise Pipeline Starting...")
        logger.info(f"📋 Requirements: {self.config.requirements_file}")
        logger.info(f"🗄️  Database: {self.config.database_type.value}")
        logger.info(f"🖥️  Frontend: {self.config.frontend_type.value}")
        logger.info(f"⚙️  Backend: {self.config.backend_type.value}")
        logger.info("=" * 60)

        # ─── Phase 1: Requirements Analysis ───────────────────────
        jira_csv_content = self.run_phase_1_requirements()

        # ─── Phase 2: User Stories ────────────────────────────────
        if jira_csv_content:
            self.run_phase_2_user_stories(jira_csv_content)
        else:
            logger.warning("Skipping Phase 2: No CSV from Phase 1")

        # ─── Phase 3: Jira Import ─────────────────────────────────
        if jira_csv_content:
            self.run_phase_3_jira_import(jira_csv_content)
        else:
            logger.warning("Skipping Phase 3: No CSV content")

        # ─── Phase 4: Architecture ────────────────────────────────
        architecture_content = self.run_phase_4_architecture()

        # ─── Phase 5: Database ───────────────────────────────────
        self.run_phase_5_database()

        # ─── Phase 6: Frontend ───────────────────────────────────
        self.run_phase_6_frontend()

        # ─── Phase 7: Backend ────────────────────────────────────
        # --- Phase 7a: Backend - Domain Layer ----------------------------
        self.run_phase_7a_backend_domain()

        # --- Phase 7b: Backend - Application Layer -----------------------
        self.run_phase_7b_backend_application()

        # --- Phase 7c: Backend - Infrastructure Layer --------------------
        self.run_phase_7c_backend_infrastructure()

        # --- Phase 7d: Backend - API Layer --------------------------------
        self.run_phase_7d_backend_api_layer()

        # ─── Phase 8: Integration ─────────────────────────────────
        self.run_phase_8_integration()

        # ─── Phase 9: Testing ─────────────────────────────────────
        self.run_phase_9_testing()

        # ─── Phase 10: Security ───────────────────────────────────
        self.run_phase_10_security()

        # ─── Phase 11: Performance ────────────────────────────────
        self.run_phase_11_performance()

        # ─── Phase 12: Code Review ────────────────────────────────
        arch_summary = architecture_content[:3000] if architecture_content else "Architecture not generated"
        code_review_content = self.run_phase_12_code_review(arch_summary)

        # ─── Phase 13: Bug Fix ────────────────────────────────────
        if code_review_content:
            self.run_phase_13_bug_fix(code_review_content[:3000])
        else:
            logger.warning("Skipping Phase 13: No code review findings")

        # ─── Phase 14: Refactor ───────────────────────────────────
        self.run_phase_14_refactor(arch_summary)

        # ─── Phase 15: DevOps ─────────────────────────────────────
        self.run_phase_15_devops()

        # ─── Phase 16: Documentation ──────────────────────────────
        self.run_phase_16_documentation()

        # ─── Generate Final Report ────────────────────────────────
        pipeline_report = self.generate_pipeline_report(total_start_time)
        write_output_file(pipeline_report, "reports/pipeline_execution_report.md")

        total_time = time.time() - total_start_time
        logger.success(f"🎉 Pipeline completed in {total_time:.1f}s")
        logger.info(f"✅ Successful: {self.pipeline_result.successful_agents}")
        logger.info(f"❌ Failed: {self.pipeline_result.failed_agents}")

        return self.pipeline_result
