"""Embedding generation service."""

from openai import OpenAI

from config.settings import settings
from utils.exceptions import (
    EmbeddingGenerationError,
)
from utils.logger import get_logger

logger = get_logger(__name__)


class EmbeddingService:
    """
    Generates vector embeddings.
    """

    def __init__(self) -> None:
        """
        Initialize OpenAI client.
        """

        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY
        )

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        """
        Generate embedding vector.

        Args:
            text: Input text.

        Returns:
            Embedding vector.
        """

        try:
            response = (
                self.client.embeddings.create(
                    model="text-embedding-3-small",
                    input=text,
                )
            )

            embedding = (
                response.data[0].embedding
            )

            logger.info(
                "Embedding generated successfully"
            )

            return embedding

        except Exception as exc:
            logger.exception(
                "Embedding generation failed"
            )

            raise EmbeddingGenerationError(
                str(exc)
            ) from exc