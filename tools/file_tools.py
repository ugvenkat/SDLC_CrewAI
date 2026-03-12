"""
File reading tool for SDLC CrewAI Pipeline agents
"""
from pathlib import Path
from crewai.tools import BaseTool
from loguru import logger


class FileReadTool(BaseTool):
    """Tool to read file contents."""

    name: str = "File Reader"
    description: str = (
        "Reads the content of a file. "
        "Input should be the file path as a string. "
        "Returns the file content as text."
    )

    def _run(self, file_path: str) -> str:
        """Read and return file content."""
        try:
            path = Path(file_path.strip())
            if not path.exists():
                return f"Error: File not found at path: {file_path}"
            if not path.is_file():
                return f"Error: Path is not a file: {file_path}"

            with open(path, "r", encoding="utf-8") as f:
                content = f.read()

            logger.debug(f"Read file: {file_path} ({len(content)} chars)")
            return content

        except PermissionError:
            return f"Error: Permission denied reading file: {file_path}"
        except UnicodeDecodeError:
            return f"Error: File encoding not supported (not UTF-8): {file_path}"
        except Exception as e:
            return f"Error reading file {file_path}: {str(e)}"


class FileWriteTool(BaseTool):
    """Tool to write content to a file."""

    name: str = "File Writer"
    description: str = (
        "Writes content to a file, creating directories as needed. "
        "Input should be a JSON string with 'path' and 'content' keys. "
        "Returns confirmation message."
    )

    def _run(self, input_data: str) -> str:
        """Write content to file."""
        import json
        try:
            data = json.loads(input_data)
            file_path = data.get("path", "")
            content = data.get("content", "")

            if not file_path:
                return "Error: No file path provided"

            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)

            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

            logger.info(f"Wrote file: {file_path} ({len(content)} chars)")
            return f"Successfully wrote {len(content)} characters to {file_path}"

        except json.JSONDecodeError:
            return "Error: Input must be valid JSON with 'path' and 'content' keys"
        except Exception as e:
            return f"Error writing file: {str(e)}"
