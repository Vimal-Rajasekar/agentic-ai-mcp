"""Memory related models."""

from pydantic import BaseModel
from pydantic import Field


class MemoryRecord(BaseModel):
    """
    Memory document model.
    """

    content: str

    source: str

    metadata: dict = Field(
        default_factory=dict,
    )


class MemorySearchResult(BaseModel):
    """
    ChromaDB search result.
    """

    document_id: str

    content: str

    metadata: dict

    score: float