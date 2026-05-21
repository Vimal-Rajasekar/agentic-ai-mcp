"""Business analysis tasks."""

from crewai import Task


def create_analysis_task(
    agent,
    project_request,
):
    """
    Create business analysis task.
    """

    return Task(
        description=f"""
        Analyze the following software project.

        Project Name:
        {project_request["project_name"]}

        Description:
        {project_request["project_description"]}

        Tech Stack:
        {", ".join(project_request["tech_stack"])}

        Your responsibilities:
        1. Identify business objectives
        2. Identify core functional requirements
        3. Identify non-functional requirements
        4. Identify APIs needed

        Keep response concise but technical.
        """,
        expected_output="""
        Structured requirement analysis.
        """,
        agent=agent,
    )