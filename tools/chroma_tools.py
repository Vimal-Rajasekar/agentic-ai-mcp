"""ChromaDB semantic memory tools."""

import uuid

import chromadb

from crewai.tools import tool

from utils.logger import get_logger

logger = get_logger(__name__)

# Initialize persistent ChromaDB client
client = chromadb.PersistentClient(
    path="./memory/chroma_db"
)

# Create or load collection
collection = client.get_or_create_collection(
    name="project_memory"
)

@tool("Save Project Memory")
def save_project_memory(
    content: str = "",
) -> str:
    """
    Save semantic memory into ChromaDB.

    Args:
        content: Content to store.

    Returns:
        Success message.
    """

    try:
        if not content:
            return (
                "No content provided."
            )

        if isinstance(content, dict):
            content = str(
                content.get(
                    "description",
                    content,
                )
            )

        content = str(content)

        collection.add(
            documents=[content],
            ids=[str(uuid.uuid4())],
        )

        logger.info(
            "Memory stored successfully"
        )

        return (
            "Memory stored successfully."
        )

    except Exception as exc:
        logger.exception(
            "Failed storing memory"
        )

        return str(exc)

@tool("Search Project Memory")
def search_project_memory(
    query: str = "",
) -> str:
    """
    Search semantic memory.

    Args:
        query: Search query.

    Returns:
        Retrieved memory.
    """

    try:
        if not query:
            return (
                "No query provided."
            )

        if isinstance(query, dict):
            query = str(
                query.get(
                    "description",
                    query,
                )
            )

        query = str(query)

        results = collection.query(
            query_texts=[query],
            n_results=3,
        )

        documents = results.get(
            "documents",
            [[]],
        )[0]

        if not documents:
            return (
                "No memory found."
            )

        return "\n".join(documents)

    except Exception as exc:
        logger.exception(
            "Memory search failed"
        )

        return str(exc)