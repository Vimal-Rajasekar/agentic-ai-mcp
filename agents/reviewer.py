"""Code reviewer agent."""

from crewai import Agent

from services.llm_service import (
    LLMService,
)

from tools.filesystem_tools import (
    read_file,
)

from tools.github_tools import (
    generate_pr_summary,
)

from tools.chroma_tools import (
    save_project_memory,
    search_project_memory,
)

from utils.constants import (
    AGENT_ROLES,
)


class ReviewerAgent:
    """
    Code review and optimization agent.
    """

    @staticmethod
    def create() -> Agent:
        """
        Create reviewer agent.

        Returns:
            CrewAI Agent.
        """

        return Agent(
            role=AGENT_ROLES["reviewer"],
            goal=(
                "Review generated code for "
                "production readiness, security, "
                "maintainability and scalability."
            ),
            backstory=(
                "You are a principal engineer "
                "specialized in large-scale "
                "software quality, architecture "
                "reviews and engineering excellence."
            ),
            verbose=False,
            memory=True,
            allow_delegation=False,
            tools=[
                # read_file,
                generate_pr_summary,
                # save_project_memory,
                # search_project_memory,
            ],
            llm=LLMService.create_llm(),
        )