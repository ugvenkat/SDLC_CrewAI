"""
Base Pydantic models for SDLC CrewAI Pipeline
"""
from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field


class DatabaseType(str, Enum):
    SQLSERVER = "sqlserver"
    ORACLE = "oracle"
    POSTGRESQL = "postgresql"


class FrontendType(str, Enum):
    REACT = "react"
    ANGULAR = "angular"


class BackendType(str, Enum):
    DOTNET = "dotnet"
    PYTHON = "python"
    JAVA = "java"
    NODEJS = "nodejs"


class Priority(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class UserStory(BaseModel):
    epic: str = Field(..., description="Epic name")
    story_id: str = Field(..., description="Story identifier e.g. STORY-001")
    story_title: str = Field(..., description="Short title of the story")
    user_story: str = Field(..., description="As a... I want... So that...")
    priority: Priority = Field(..., description="Story priority")
    story_points: int = Field(..., ge=1, le=13, description="Fibonacci story points")
    labels: List[str] = Field(default_factory=list, description="Story labels/tags")
    component: str = Field(..., description="System component")
    sprint: str = Field(..., description="Sprint assignment")
    acceptance_criteria: List[str] = Field(..., description="Acceptance criteria list")


class TechnicalStory(BaseModel):
    story_id: str
    technical_title: str
    implementation_notes: str
    api_endpoints: List[str] = Field(default_factory=list)
    database_changes: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)
    gherkin_scenarios: List[str] = Field(default_factory=list)
    definition_of_done: List[str] = Field(default_factory=list)


class PipelineConfig(BaseModel):
    requirements_file: str = Field(..., description="Path to requirements file")
    database_type: DatabaseType = Field(default=DatabaseType.POSTGRESQL)
    frontend_type: FrontendType = Field(default=FrontendType.REACT)
    backend_type: BackendType = Field(default=BackendType.PYTHON)
    jira_url: Optional[str] = None
    jira_project_key: Optional[str] = "SDLC"
    output_dir: str = Field(default="outputs")
    reports_dir: str = Field(default="reports")
    verbose: bool = Field(default=True)


class AgentResult(BaseModel):
    agent_name: str
    task_name: str
    status: str  # success | failed | skipped
    output_file: Optional[str] = None
    content_preview: Optional[str] = None
    error: Optional[str] = None
    execution_time_seconds: float = 0.0


class PipelineResult(BaseModel):
    pipeline_name: str = "SDLC CrewAI Pipeline"
    status: str  # success | partial | failed
    total_agents: int = 0
    successful_agents: int = 0
    failed_agents: int = 0
    total_execution_time_seconds: float = 0.0
    agent_results: List[AgentResult] = Field(default_factory=list)
    output_directory: str = ""
