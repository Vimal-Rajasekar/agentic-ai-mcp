"""Crew orchestration service."""

from crewai import Crew
from crewai import Process

from agents.analyst import (
    AnalystAgent,
)

from agents.architect import (
    ArchitectAgent,
)

from agents.developer import (
    DeveloperAgent,
)

from agents.reviewer import (
    ReviewerAgent,
)

from agents.tester import (
    TesterAgent,
)

from tasks.analysis_tasks import (
    create_analysis_task,
)

from tasks.architecture_tasks import (
    create_architecture_task,
)

from tasks.implementation_tasks import (
    create_implementation_task,
)

from tasks.review_tasks import (
    create_review_task,
)

from tasks.testing_tasks import (
    create_testing_task,
)

from services.observability_service import (
    ObservabilityService,
)

from utils.exceptions import (
    CrewExecutionError,
)

from utils.logger import get_logger

logger = get_logger(__name__)


class CrewService:
    """
    Handles CrewAI workflow orchestration.
    """

    @staticmethod
    def execute(
        project_name: str,
        project_description: str,
        tech_stack: list[str],
        additional_requirements: list[str],
    ):
        """
        Execute complete AI workflow.

        Args:
            project_name: Project name.
            project_description: Project description.
            tech_stack: Selected technologies.
            additional_requirements: Extra requirements.

        Returns:
            Crew execution result.
        """

        try:
            logger.info(
                "Initializing observability"
            )

            observability = (
                ObservabilityService()
            )

            trace = (
                observability.create_trace(
                    trace_name=project_name,
                )
            )

            logger.info(
                "Creating CrewAI agents"
            )

            analyst = (
                AnalystAgent.create()
            )

            architect = (
                ArchitectAgent.create()
            )

            developer = (
                DeveloperAgent.create()
            )

            reviewer = (
                ReviewerAgent.create()
            )

            tester = (
                TesterAgent.create()
            )

            logger.info(
                "Creating CrewAI tasks"
            )

            combined_description = f"""
Project Name:
{project_name}

Project Description:
{project_description}

Tech Stack:
{", ".join(tech_stack)}

Additional Requirements:
{", ".join(additional_requirements)}
"""

            analysis_task = (
                create_analysis_task(
                    agent=analyst,
                    project_request={
                        "project_name": project_name,
                        "project_description": combined_description,
                        "tech_stack": tech_stack,
                    },
                )
            )

            architecture_task = (
                create_architecture_task(
                    agent=architect,
                    analysis_task=(
                        analysis_task
                    ),
                )
            )

            implementation_task = (
                create_implementation_task(
                    agent=developer,
                    architecture_task=(
                        architecture_task
                    ),
                )
            )

            review_task = (
                create_review_task(
                    agent=reviewer,
                    implementation_task=(
                        implementation_task
                    ),
                )
            )

            testing_task = (
                create_testing_task(
                    agent=tester,
                    implementation_task=(
                        implementation_task
                    ),
                )
            )

            logger.info(
                "Building CrewAI crew"
            )

            crew = Crew(
                agents=[
                    analyst,
                    architect,
                    developer,
                    reviewer,
                    tester,
                ],
                tasks=[
                    analysis_task,
                    architecture_task,
                    implementation_task,
                    review_task,
                    testing_task,
                ],
                process=Process.sequential,
                verbose=False,
            )

            logger.info(
                "Executing CrewAI workflow"
            )

            try:
                result = crew.kickoff()

            except Exception as exc:
                logger.exception(
                    "Crew execution failed"
                )

                raise RuntimeError(
                    str(exc)
                )

            observability.log_generation(
                trace=trace,
                model="CrewAI Workflow",
                input_text=(
                    combined_description
                ),
                output_text=str(result),
            )

            logger.info(
                "Crew workflow completed"
            )

            return result

        except Exception as exc:
            logger.exception(
                "Crew execution failed"
            )

            raise CrewExecutionError(
                str(exc)
            ) from exc