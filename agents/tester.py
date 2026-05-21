"""QA testing agent."""

from crewai import Agent

from services.llm_service import (
    LLMService,
)

from tools.filesystem_tools import (
    read_file,
    write_file,
)

from tools.terminal_tools import (
    execute_terminal_command,
)

from tools.chroma_tools import (
    save_project_memory,
    search_project_memory,
)

from utils.constants import (
    AGENT_ROLES,
)


class TesterAgent:
    """
    Testing and QA automation agent.
    """

    @staticmethod
    def create() -> Agent:
        """
        Create tester agent.

        Returns:
            CrewAI Agent.
        """

        return Agent(
            role=AGENT_ROLES["tester"],
            goal=(
                "Validate software quality through "
                "automated testing, validation and "
                "performance verification."
            ),
            backstory=(
                "You are a QA automation engineer "
                "specialized in integration testing, "
                "backend validation, performance "
                "testing and CI/CD pipelines."
            ),
            verbose=False,
            memory=True,
            allow_delegation=False,
            tools=[
                # read_file,
                # write_file,
                execute_terminal_command,
                # save_project_memory,
                # search_project_memory,
            ],
            llm=LLMService.create_llm(),
        )