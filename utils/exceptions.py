"""Custom application exceptions."""


class CrewExecutionError(Exception):
    """
    Raised when CrewAI execution fails.
    """


class ChromaDBError(Exception):
    """
    Raised when ChromaDB operation fails.
    """


class RedisConnectionError(Exception):
    """
    Raised when Redis connection fails.
    """


class MCPServerError(Exception):
    """
    Raised when MCP server operation fails.
    """


class ToolExecutionError(Exception):
    """
    Raised when CrewAI tool execution fails.
    """


class EmbeddingGenerationError(Exception):
    """
    Raised when embedding generation fails.
    """