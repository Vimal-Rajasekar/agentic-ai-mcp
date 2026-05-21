"""Request models."""

from pydantic import BaseModel
from pydantic import Field


class ProjectGenerationRequest(BaseModel):
    """
    Incoming project generation request.
    """

    project_name: str = Field(
        ...,
        min_length=3,
        max_length=100,
    )

    project_description: str = Field(
        ...,
        min_length=10,
    )

    tech_stack: list[str] = Field(
        default_factory=list,
    )

    additional_requirements: list[str] = Field(
        default_factory=list,
    )