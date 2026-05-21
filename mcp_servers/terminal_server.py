"""Terminal MCP server."""

import subprocess

from fastmcp import FastMCP

from utils.constants import (
    REQUEST_TIMEOUT,
)
from utils.logger import get_logger

logger = get_logger(__name__)

mcp = FastMCP(
    name="terminal-server",
)

BLOCKED_COMMANDS = [
    "rm -rf",
    "shutdown",
    "reboot",
    "mkfs",
    "dd",
]


@mcp.tool()
def execute_command(
    command: str,
) -> str:
    """
    Execute terminal command safely.

    Args:
        command: Shell command.

    Returns:
        Command output.
    """

    try:
        if any(
            blocked in command
            for blocked in BLOCKED_COMMANDS
        ):
            return (
                "Blocked dangerous command."
            )

        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=REQUEST_TIMEOUT,
        )

        logger.info(
            "Command executed successfully",
            extra={
                "command": command,
            },
        )

        return f"""
STDOUT:
{result.stdout}

STDERR:
{result.stderr}
"""

    except Exception as exc:
        logger.exception(
            "Command execution failed"
        )

        return str(exc)


if __name__ == "__main__":
    mcp.run()