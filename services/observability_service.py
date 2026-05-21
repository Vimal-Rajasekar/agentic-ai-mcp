"""Observability and tracing service."""

from langfuse import Langfuse

from config.settings import settings
from utils.logger import get_logger

logger = get_logger(__name__)


class ObservabilityService:
    """
    Handles observability and tracing.
    """

    def __init__(self) -> None:
        """
        Initialize Langfuse client.
        """

        self.client = Langfuse(
            public_key=settings.LANGFUSE_PUBLIC_KEY,
            secret_key=settings.LANGFUSE_SECRET_KEY,
            host=settings.LANGFUSE_HOST,
        )

    def create_trace(
        self,
        trace_name: str,
        user_id: str | None = None,
    ):
        """
        Create observability trace.

        Args:
            trace_name: Trace name.
            user_id: Optional user ID.

        Returns:
            Langfuse trace.
        """

        trace = self.client.trace(
            name=trace_name,
            user_id=user_id,
        )

        logger.info(
            "Trace created successfully",
            extra={
                "trace_name": trace_name,
            },
        )

        return trace

    def log_generation(
        self,
        trace,
        model: str,
        input_text: str,
        output_text: str,
    ) -> None:
        """
        Log LLM generation event.

        Args:
            trace: Langfuse trace.
            model: Model name.
            input_text: Prompt input.
            output_text: LLM output.
        """

        trace.generation(
            name="llm_generation",
            model=model,
            input=input_text,
            output=output_text,
        )

        logger.info(
            "Generation logged successfully"
        )