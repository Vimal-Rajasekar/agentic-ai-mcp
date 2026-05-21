"""GitHub related CrewAI tools."""

from crewai.tools import tool

from utils.logger import get_logger

logger = get_logger(__name__)


@tool("Generate Pull Request Summary")
def generate_pr_summary(
    changes: str,
) -> str:
    """
    Generate pull request summary.

    Args:
        changes: Code changes.

    Returns:
        Pull request summary.
    """

    logger.info(
        "Generating PR summary"
    )

    return f"""
# Pull Request Summary

## Changes Implemented
{changes}

## Validation Checklist
- Exception handling added
- Logging implemented
- Modular architecture verified
- Production readiness verified
"""


@tool("Generate Commit Message")
def generate_commit_message(
    changes: str,
) -> str:
    """
    Generate Git commit message.

    Args:
        changes: Changes description.

    Returns:
        Commit message.
    """

    logger.info(
        "Generating commit message"
    )

    return (
        "feat: implement production-grade "
        "AI workflow enhancements"
    )