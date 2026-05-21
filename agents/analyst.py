"""Business analyst agent."""

from crewai import Agent

from services.llm_service import (
    LLMService,
)

from tools.chroma_tools import (
    save_project_memory,
    search_project_memory,
)

from utils.constants import (
    AGENT_ROLES,
)


class AnalystAgent:
    """
    Requirement analysis agent.
    """

    @staticmethod
    def create() -> Agent:
        """
        Create analyst agent.

        Returns:
            CrewAI Agent.
        """

        return Agent(
            role=AGENT_ROLES["analyst"],
            goal=(
                "Analyze business requirements and "
                "convert them into scalable "
                "technical specifications."
            ),
            backstory=(
                "You are an experienced senior "
                "business analyst specialized in "
                "AI systems, SaaS products, "
                "enterprise workflows and "
                "distributed architectures."
            ),
            verbose=False,
            memory=True,
            allow_delegation=True,
            # tools=[
            #     save_project_memory,
            #     search_project_memory,
            # ],
            llm=LLMService.create_llm(),
        )