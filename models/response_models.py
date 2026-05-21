"""Response models."""

from pydantic import BaseModel


class AgentResult(BaseModel):
    """
    Individual agent result.
    """

    agent_name: str

    status: str

    output: str


class ProjectGenerationResponse(BaseModel):
    """
    Final API response model.
    """

    success: bool

    project_name: str

    results: list[AgentResult]