"""Implementation tasks."""

from crewai import Task


def create_implementation_task(
    agent,
    architecture_task,
) -> Task:
    """
    Create software implementation task.

    Args:
        agent: Assigned CrewAI agent.
        architecture_task: Architecture task.

    Returns:
        CrewAI Task.
    """

    return Task(
        description="""
Implement production-grade software components
based on the architecture specification.

Your responsibilities:
1. Implement modular architecture
2. Follow SOLID principles
3. Add type hints
4. Add exception handling
5. Add structured logging
6. Add reusable utilities
7. Ensure production readiness
8. Optimize maintainability
9. Ensure clean separation of concerns
10. Add proper documentation

Implementation requirements:
- FastAPI backend
- CrewAI orchestration
- MCP integration
- ChromaDB memory
- Redis state management
- Docker compatibility
- Async-safe design
- Production logging
""",
        expected_output="""
Production-ready implementation including:
- Clean modular code
- API implementation
- Agent orchestration
- Tool integration
- Memory management
- Logging
- Exception handling
- Documentation
- Scalable architecture
""",
        context=[architecture_task],
        agent=agent,
    )