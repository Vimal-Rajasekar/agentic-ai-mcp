"""Developer agent."""

from crewai import Agent

from services.llm_service import (
    LLMService,
)

from tools.filesystem_tools import (
    write_file,
    read_file,
)

from tools.chroma_tools import (
    save_project_memory,
    search_project_memory,
)

from tools.github_tools import (
    generate_commit_message,
)

from utils.constants import (
    AGENT_ROLES,
)


class DeveloperAgent:
    """
    Software implementation agent.
    """

    @staticmethod
    def create() -> Agent:
        """
        Create developer agent.

        Returns:
            CrewAI Agent.
        """

        return Agent(
            role=AGENT_ROLES["developer"],
            goal=(
                "Build production-ready scalable "
                "backend systems using clean "
                "architecture principles."
            ),
            backstory=(
                "You are a senior backend engineer "
                "with strong expertise in "
                "microservices, distributed systems, "
                "AI applications and DevOps."
            ),
            verbose=False,
            memory=True,
            allow_delegation=False,
            tools=[
                # write_file,
                # read_file,
                generate_commit_message,
                # save_project_memory,
                # search_project_memory,
            ],
            llm=LLMService.create_llm(),
        )