"""Architecture design tasks."""

from crewai import Task


def create_architecture_task(
    agent,
    analysis_task,
) -> Task:
    """
    Create architecture design task.

    Args:
        agent: Assigned CrewAI agent.
        analysis_task: Previous analysis task.

    Returns:
        CrewAI Task.
    """

    return Task(
        description="""
Design a production-grade software architecture
based on the provided requirement analysis.

Your responsibilities:
1. Design scalable system architecture
2. Define modular folder structure
3. Define microservice boundaries
4. Design API contracts
5. Define database strategy
6. Define caching strategy
7. Define observability strategy
8. Define deployment strategy
9. Define CI/CD approach
10. Define security architecture

The architecture should support:
- scalability
- maintainability
- fault tolerance
- observability
- AI workflow orchestration
- semantic memory
- MCP integrations
""",
        expected_output="""
A production-grade architecture document including:
- System architecture
- Service boundaries
- Data flow
- Folder structure
- Database strategy
- Cache strategy
- Observability architecture
- Security design
- Deployment architecture
- Infrastructure recommendations
""",
        context=[analysis_task],
        agent=agent,
    )