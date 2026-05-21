"""Code review tasks."""

from crewai import Task


def create_review_task(
    agent,
    implementation_task,
) -> Task:
    """
    Create code review task.

    Args:
        agent: Assigned CrewAI agent.
        implementation_task: Implementation task.

    Returns:
        CrewAI Task.
    """

    return Task(
        description="""
Review the generated implementation for
production readiness and engineering quality.

Your responsibilities:
1. Review architecture consistency
2. Review code quality
3. Review security practices
4. Review scalability
5. Review modularity
6. Review maintainability
7. Identify anti-patterns
8. Suggest optimizations
9. Validate exception handling
10. Validate observability

Focus heavily on:
- enterprise readiness
- distributed systems quality
- scalability
- resilience
- AI workflow robustness
""",
        expected_output="""
Detailed engineering review including:
- Code quality analysis
- Architecture validation
- Security review
- Performance recommendations
- Scalability analysis
- Refactoring suggestions
- Production readiness score
- Final engineering approval
""",
        context=[implementation_task],
        agent=agent,
    )