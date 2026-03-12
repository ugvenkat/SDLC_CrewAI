"""
Agent Factory for SDLC CrewAI Pipeline
Creates and configures all CrewAI agents from YAML definitions
"""
import yaml
from pathlib import Path
from typing import Dict, Optional
from loguru import logger
from crewai import Agent, LLM

from tools.jira_tool import JiraImportTool
from tools.file_tools import FileReadTool, FileWriteTool


class AgentFactory:
    """Factory class for creating SDLC pipeline agents."""

    def __init__(self, config_path: str = "config/agents.yaml", model: str = "claude-sonnet-4-20250514"):
        self.config_path = config_path
        self.model = model
        self.agents_config = self._load_config()
        self.llm = self._create_llm()
        self._agents_cache: Dict[str, Agent] = {}

    def _load_config(self) -> dict:
        """Load agent configurations from YAML file."""
        path = Path(self.config_path)
        if not path.exists():
            raise FileNotFoundError(f"Agent config not found: {self.config_path}")

        with open(path, "r") as f:
            config = yaml.safe_load(f)

        logger.info(f"Loaded {len(config)} agent configurations from {self.config_path}")
        return config

    def _create_llm(self) -> LLM:
        """Create the LLM instance for all agents."""
        return LLM(
            model=f"anthropic/{self.model}",
            temperature=0.1,
            max_tokens=8192,
        )

    def _get_agent_config(self, agent_name: str) -> dict:
        """Get configuration for a specific agent."""
        if agent_name not in self.agents_config:
            raise KeyError(f"Agent '{agent_name}' not found in config. "
                          f"Available: {list(self.agents_config.keys())}")
        return self.agents_config[agent_name]

    def create_requirements_agent(self) -> Agent:
        """Create the Requirements Analysis Agent."""
        config = self._get_agent_config("requirements_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
            tools=[FileReadTool()],
        )

    def create_user_story_agent(self) -> Agent:
        """Create the User Story Technical Agent."""
        config = self._get_agent_config("user_story_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
            tools=[FileReadTool()],
        )

    def create_jira_agent(self) -> Agent:
        """Create the Jira Import Agent."""
        config = self._get_agent_config("jira_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 5),
            tools=[JiraImportTool(), FileReadTool()],
        )

    def create_architecture_agent(self) -> Agent:
        """Create the Architecture Design Agent."""
        config = self._get_agent_config("architecture_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
        )

    def create_database_agent(self) -> Agent:
        """Create the Database Design Agent."""
        config = self._get_agent_config("database_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
        )

    def create_frontend_agent(self) -> Agent:
        """Create the Frontend Architecture Agent."""
        config = self._get_agent_config("frontend_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
        )

    def create_backend_domain_agent(self) -> Agent:
        """Create the Backend Domain Layer Agent."""
        config = self._get_agent_config("backend_domain_agent")
        return Agent(role=config["role"], goal=config["goal"], backstory=config["backstory"],
            llm=self.llm, verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False), max_iter=config.get("max_iter", 15))

    def create_backend_application_agent(self) -> Agent:
        """Create the Backend Application Layer Agent."""
        config = self._get_agent_config("backend_application_agent")
        return Agent(role=config["role"], goal=config["goal"], backstory=config["backstory"],
            llm=self.llm, verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False), max_iter=config.get("max_iter", 15))

    def create_backend_infrastructure_agent(self) -> Agent:
        """Create the Backend Infrastructure Layer Agent."""
        config = self._get_agent_config("backend_infrastructure_agent")
        return Agent(role=config["role"], goal=config["goal"], backstory=config["backstory"],
            llm=self.llm, verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False), max_iter=config.get("max_iter", 15))

    def create_backend_api_layer_agent(self) -> Agent:
        """Create the Backend API Layer Agent."""
        config = self._get_agent_config("backend_api_layer_agent")
        return Agent(role=config["role"], goal=config["goal"], backstory=config["backstory"],
            llm=self.llm, verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False), max_iter=config.get("max_iter", 15))

    def create_integration_agent(self) -> Agent:
        """Create the Integration Architecture Agent."""
        config = self._get_agent_config("integration_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_test_agent(self) -> Agent:
        """Create the Test Engineering Agent."""
        config = self._get_agent_config("test_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 10),
        )

    def create_security_agent(self) -> Agent:
        """Create the Security Analysis Agent."""
        config = self._get_agent_config("security_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_performance_agent(self) -> Agent:
        """Create the Performance Engineering Agent."""
        config = self._get_agent_config("performance_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_code_review_agent(self) -> Agent:
        """Create the Code Review Agent."""
        config = self._get_agent_config("code_review_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_bug_fix_agent(self) -> Agent:
        """Create the Bug Fix Agent."""
        config = self._get_agent_config("bug_fix_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_refactor_agent(self) -> Agent:
        """Create the Refactoring Agent."""
        config = self._get_agent_config("refactor_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_devops_agent(self) -> Agent:
        """Create the DevOps Agent."""
        config = self._get_agent_config("devops_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )

    def create_documentation_agent(self) -> Agent:
        """Create the Documentation Agent."""
        config = self._get_agent_config("documentation_agent")
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            llm=self.llm,
            verbose=config.get("verbose", True),
            allow_delegation=config.get("allow_delegation", False),
            max_iter=config.get("max_iter", 8),
        )
