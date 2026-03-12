"""
Centralized logging configuration for SDLC CrewAI Pipeline
"""
import sys
import os
from loguru import logger
from pathlib import Path


def setup_logger(log_level: str = "INFO", log_dir: str = "logs") -> None:
    """Configure loguru logger with file and console handlers."""
    # Remove default handler
    logger.remove()

    # Create log directory
    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    # Console handler with colors
    logger.add(
        sys.stdout,
        level=log_level,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level>"
        ),
        colorize=True,
    )

    # File handler - all logs
    logger.add(
        log_path / "sdlc_pipeline_{time:YYYY-MM-DD}.log",
        level="DEBUG",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
        rotation="1 day",
        retention="30 days",
        compression="gz",
    )

    # Error log - errors only
    logger.add(
        log_path / "sdlc_errors_{time:YYYY-MM-DD}.log",
        level="ERROR",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
        rotation="1 day",
        retention="30 days",
    )

    logger.info(f"Logger initialized. Log level: {log_level}")


def get_logger(name: str):
    """Get a named logger instance."""
    return logger.bind(name=name)
