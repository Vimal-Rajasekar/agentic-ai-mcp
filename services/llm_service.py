"""LLM service."""

from crewai import LLM

from config.settings import settings


class LLMService:
    """
    Handles LLM initialization.
    """

    @staticmethod
    def create_llm() -> LLM:
        """
        Create Groq-powered CrewAI LLM.

        Returns:
            Configured LLM instance.
        """

        return LLM(
            model="groq/llama-3.3-70b-versatile",
            api_key=settings.GROQ_API_KEY,
            temperature=0.2,
        )