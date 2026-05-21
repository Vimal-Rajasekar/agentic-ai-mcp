"""Filesystem CrewAI tools."""

from pathlib import Path

from crewai.tools import tool

from utils.exceptions import ToolExecutionError
from utils.logger import get_logger

logger = get_logger(__name__)


@tool("Write File Tool")
def write_file(
    path: str,
    content: str,
) -> str:
    """
    Write content into a file.

    Args:
        path: Target file path.
        content: File content.

    Returns:
        Success message.
    """

    try:
        file_path = Path(path)

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        file_path.write_text(
            content,
            encoding="utf-8",
        )

        logger.info(
            "File written successfully",
            extra={
                "path": path,
            },
        )

        return (
            f"File written successfully: {path}"
        )

    except Exception as exc:
        logger.exception(
            "File write failed"
        )

        raise ToolExecutionError(
            str(exc)
        ) from exc


@tool("Read File Tool")
def read_file(path: str) -> str:
    """
    Read file content.

    Args:
        path: File path.

    Returns:
        File content.
    """

    try:
        content = Path(path).read_text(
            encoding="utf-8",
        )

        logger.info(
            "File read successfully",
            extra={
                "path": path,
            },
        )

        return content

    except Exception as exc:
        logger.exception(
            "File read failed"
        )

        raise ToolExecutionError(
            str(exc)
        ) from exc


@tool("List Directory Tool")
def list_directory(path: str) -> str:
    """
    List directory contents.

    Args:
        path: Directory path.

    Returns:
        Directory contents.
    """

    try:
        directory = Path(path)

        if not directory.exists():
            return "Directory does not exist."

        items = [
            str(item)
            for item in directory.iterdir()
        ]

        logger.info(
            "Directory listed successfully",
            extra={
                "path": path,
            },
        )

        return "\n".join(items)

    except Exception as exc:
        logger.exception(
            "Directory listing failed"
        )

        raise ToolExecutionError(
            str(exc)
        ) from exc