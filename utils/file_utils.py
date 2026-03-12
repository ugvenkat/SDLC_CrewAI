"""
File utility functions for SDLC CrewAI Pipeline
"""
import os
import csv
import json
from pathlib import Path
from typing import Optional, Dict, Any
from loguru import logger


def ensure_directory(path: str) -> Path:
    """Create directory if it doesn't exist."""
    dir_path = Path(path)
    dir_path.mkdir(parents=True, exist_ok=True)
    return dir_path


def read_requirements_file(file_path: str) -> str:
    """Read requirements from a text file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Requirements file not found: {file_path}")

    with open(path, "r", encoding="utf-8") as f:
        content = f.read().strip()

    if not content:
        raise ValueError(f"Requirements file is empty: {file_path}")

    logger.info(f"Read requirements from {file_path} ({len(content)} characters)")
    return content


def write_output_file(content: str, output_path: str) -> str:
    """Write content to an output file, creating directories as needed."""
    path = Path(output_path)
    ensure_directory(str(path.parent))

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    logger.info(f"Written output to {output_path} ({len(content)} characters)")
    return str(path.absolute())


def read_csv_file(file_path: str) -> str:
    """Read CSV file and return as string."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def save_json_report(data: Dict[str, Any], output_path: str) -> str:
    """Save a dictionary as a JSON report."""
    path = Path(output_path)
    ensure_directory(str(path.parent))

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)

    logger.info(f"Saved JSON report to {output_path}")
    return str(path.absolute())


def get_output_path(base_dir: str, subdir: str, filename: str) -> str:
    """Construct an output file path."""
    return str(Path(base_dir) / subdir / filename)


def create_project_structure(base_dir: str) -> None:
    """Create all required output directories."""
    directories = [
        "outputs/jira",
        "outputs/architecture",
        "outputs/database",
        "outputs/frontend",
        "outputs/backend",
        "outputs/integration",
        "outputs/tests",
        "outputs/security",
        "outputs/performance",
        "outputs/devops",
        "outputs/documentation",
        "reports",
        "logs",
    ]

    for directory in directories:
        full_path = Path(base_dir) / directory
        ensure_directory(str(full_path))

    logger.info(f"Created project structure under {base_dir}")
