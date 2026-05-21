"""Terminal execution CrewAI tools."""

import subprocess

from crewai.tools import tool

from utils.constants import (
    REQUEST_TIMEOUT,
)
from utils.exceptions import ToolExecutionError
from utils.logger import get_logger

logger = get_logger(__name__)


@tool("Execute Terminal Command")
def execute_terminal_command(
    command: str,
) -> str:
    """
    Execute terminal command safely.

    Args:
        command: Shell command.

    Returns:
        Command output.
    """

    blocked_commands = [
        "rm -rf",
        "shutdown",
        "reboot",
        "mkfs",
    ]

    if any(
        blocked in command
        for blocked in blocked_commands
    ):
        raise ToolExecutionError(
            "Blocked dangerous command."
        )

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=REQUEST_TIMEOUT,
        )

        logger.info(
            "Terminal command executed",
            extra={
                "command": command,
            },
        )

        return (
            f"STDOUT:\n{result.stdout}\n\n"
            f"STDERR:\n{result.stderr}"
        )

    except Exception as exc:
        logger.exception(
            "Terminal execution failed"
        )

        raise ToolExecutionError(
            str(exc)
        ) from exc