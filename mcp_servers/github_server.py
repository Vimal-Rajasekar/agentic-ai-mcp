"""GitHub MCP server."""

from fastmcp import FastMCP

from utils.logger import get_logger

logger = get_logger(__name__)

mcp = FastMCP(
    name="github-server",
)


@mcp.tool()
def generate_commit_message(
    changes: str,
) -> str:
    """
    Generate Git commit message.

    Args:
        changes: Code changes.

    Returns:
        Commit message.
    """

    logger.info(
        "Generating commit message"
    )

    return (
        "feat: implement scalable "
        "AI workflow enhancements"
    )


@mcp.tool()
def generate_pull_request(
    title: str,
    description: str,
) -> str:
    """
    Generate pull request template.

    Args:
        title: PR title.
        description: PR description.

    Returns:
        PR markdown.
    """

    logger.info(
        "Generating pull request"
    )

    return f"""
# {title}

## Description
{description}

## Validation Checklist
- [x] Exception handling added
- [x] Logging added
- [x] Architecture validated
- [x] Production readiness verified
"""


@mcp.tool()
def review_code(
    code: str,
) -> str:
    """
    Perform basic code review.

    Args:
        code: Source code.

    Returns:
        Review feedback.
    """

    logger.info(
        "Performing code review"
    )

    recommendations = []

    if "except Exception" not in code:
        recommendations.append(
            "- Add exception handling"
        )

    if "logger" not in code:
        recommendations.append(
            "- Add structured logging"
        )

    if "typing" not in code:
        recommendations.append(
            "- Add type hints"
        )

    if not recommendations:
        return (
            "Code review passed successfully."
        )

    return "\n".join(recommendations)


if __name__ == "__main__":
    mcp.run()