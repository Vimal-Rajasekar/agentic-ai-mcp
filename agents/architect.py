"""Software architect agent."""

from crewai import Agent

from services.llm_service import (
    LLMService,
)

from tools.chroma_tools import (
    save_project_memory,
    search_project_memory,
)

from tools.filesystem_tools import (
    write_file,
)

from utils.constants import (
    AGENT_ROLES,
)


class ArchitectAgent:
    """
    System architecture agent.
    """

    @staticmethod
    def create() -> Agent:
        """
        Create architect agent.

        Returns:
            CrewAI Agent.
        """

        return Agent(
            role=AGENT_ROLES["architect"],
            goal=(
                "Design highly scalable "
                "enterprise-grade software "
                "architectures."
            ),
            backstory=(
                "You are a principal software "
                "architect with expertise in "
                "distributed systems, cloud-native "
                "applications, AI infrastructure "
                "and production-grade platforms."
            ),
            verbose=False,
            memory=True,
            allow_delegation=True,
            tools=[
                # write_file,
                # save_project_memory,
                # search_project_memory,
            ],
            llm=LLMService.create_llm(),
        )