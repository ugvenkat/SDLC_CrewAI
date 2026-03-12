"""
Configuration loader for SDLC CrewAI Pipeline
Loads settings from .env file and environment variables
"""
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from loguru import logger

from models.base_models import DatabaseType, FrontendType, BackendType, PipelineConfig


def load_environment(env_file: str = ".env") -> None:
    """Load environment variables from .env file."""
    env_path = Path(env_file)
    if env_path.exists():
        load_dotenv(env_path)
        logger.info(f"Loaded environment from {env_file}")
    else:
        # Try .env.example as fallback for guidance
        example_path = Path(".env.example")
        if example_path.exists():
            logger.warning(
                f".env file not found. Please copy .env.example to .env and configure it."
            )
        logger.warning(f"No .env file found at {env_file}. Using environment variables.")


def get_required_env(key: str) -> str:
    """Get a required environment variable, raising error if missing."""
    value = os.getenv(key)
    if not value:
        raise ValueError(
            f"Required environment variable '{key}' is not set. "
            f"Please configure it in your .env file."
        )
    return value


def get_optional_env(key: str, default: Optional[str] = None) -> Optional[str]:
    """Get an optional environment variable with a default."""
    return os.getenv(key, default)


def load_pipeline_config(requirements_file: str) -> PipelineConfig:
    """Load pipeline configuration from environment variables."""
    load_environment()

    # Parse database type
    db_type_str = get_optional_env("DATABASE_TYPE", "postgresql").lower()
    try:
        database_type = DatabaseType(db_type_str)
    except ValueError:
        logger.warning(f"Unknown DATABASE_TYPE '{db_type_str}', defaulting to postgresql")
        database_type = DatabaseType.POSTGRESQL

    # Parse frontend type
    fe_type_str = get_optional_env("FRONTEND_TYPE", "react").lower()
    try:
        frontend_type = FrontendType(fe_type_str)
    except ValueError:
        logger.warning(f"Unknown FRONTEND_TYPE '{fe_type_str}', defaulting to react")
        frontend_type = FrontendType.REACT

    # Parse backend type
    be_type_str = get_optional_env("BACKEND_TYPE", "python").lower()
    try:
        backend_type = BackendType(be_type_str)
    except ValueError:
        logger.warning(f"Unknown BACKEND_TYPE '{be_type_str}', defaulting to python")
        backend_type = BackendType.PYTHON

    config = PipelineConfig(
        requirements_file=requirements_file,
        database_type=database_type,
        frontend_type=frontend_type,
        backend_type=backend_type,
        jira_url=get_optional_env("JIRA_URL"),
        jira_project_key=get_optional_env("JIRA_PROJECT_KEY", "SDLC"),
        output_dir=get_optional_env("OUTPUT_DIR", "outputs"),
        reports_dir=get_optional_env("REPORTS_DIR", "reports"),
        verbose=get_optional_env("VERBOSE", "true").lower() == "true",
    )

    logger.info(f"Pipeline Config Loaded:")
    logger.info(f"  Database: {config.database_type.value}")
    logger.info(f"  Frontend: {config.frontend_type.value}")
    logger.info(f"  Backend:  {config.backend_type.value}")

    return config


def get_anthropic_api_key() -> str:
    """Get and validate the Anthropic API key."""
    load_environment()
    api_key = get_optional_env("ANTHROPIC_API_KEY", "")
    if not api_key or api_key == "your_anthropic_api_key_here":
        raise ValueError(
            "ANTHROPIC_API_KEY is not configured. "
            "Please set it in your .env file."
        )
    return api_key


def get_claude_model() -> str:
    """Get the Claude model name."""
    return get_optional_env("CLAUDE_MODEL", "claude-sonnet-4-20250514")
