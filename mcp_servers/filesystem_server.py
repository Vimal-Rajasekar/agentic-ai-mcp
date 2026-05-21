"""Filesystem MCP server."""

from pathlib import Path

from fastmcp import FastMCP

from utils.logger import get_logger

logger = get_logger(__name__)

mcp = FastMCP(
    name="filesystem-server",
)


@mcp.tool()
def read_file(path: str) -> str:
    """
    Read file content.

    Args:
        path: File path.

    Returns:
        File content.
    """

    try:
        file_content = Path(
            path
        ).read_text(
            encoding="utf-8"
        )

        logger.info(
            "File read successfully",
            extra={
                "path": path,
            },
        )

        return file_content

    except Exception as exc:
        logger.exception(
            "Failed reading file"
        )

        return str(exc)


@mcp.tool()
def write_file(
    path: str,
    content: str,
) -> str:
    """
    Write content into file.

    Args:
        path: File path.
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
            "File written successfully"
        )

    except Exception as exc:
        logger.exception(
            "Failed writing file"
        )

        return str(exc)


@mcp.tool()
def list_directory(
    path: str,
) -> str:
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
            return (
                "Directory does not exist."
            )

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
            "Failed listing directory"
        )

        return str(exc)


if __name__ == "__main__":
    mcp.run()