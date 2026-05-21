"""Testing tasks."""

from crewai import Task


def create_testing_task(
    agent,
    implementation_task,
) -> Task:
    """
    Create QA and testing task.

    Args:
        agent: Assigned CrewAI agent.
        implementation_task: Implementation task.

    Returns:
        CrewAI Task.
    """

    return Task(
        description="""
Perform validation and testing strategy analysis
for the generated implementation.

Your responsibilities:
1. Define unit testing strategy
2. Define integration testing strategy
3. Define API testing strategy
4. Define performance testing
5. Define stress testing
6. Define security testing
7. Validate deployment readiness
8. Validate containerization
9. Validate reliability
10. Validate observability readiness

Focus on:
- automation
- reliability
- scalability
- backend resilience
- production stability
""",
        expected_output="""
Comprehensive QA report including:
- Testing strategy
- API validation
- Security validation
- Performance validation
- Reliability analysis
- Deployment readiness
- Observability validation
- Final QA approval
""",
        context=[implementation_task],
        agent=agent,
    )