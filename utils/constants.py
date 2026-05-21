"""Application constants."""

DEFAULT_TEMPERATURE = 0.2

DEFAULT_MEMORY_RESULTS = 5

CHROMA_COLLECTION_NAME = "software_team_memory"

REQUEST_TIMEOUT = 30

MAX_RETRY_ATTEMPTS = 3

SUPPORTED_FILE_EXTENSIONS = [
    ".py",
    ".json",
    ".yaml",
    ".yml",
    ".md",
    ".txt",
]

AGENT_ROLES = {
    "analyst": "Senior Business Analyst",
    "architect": "Software Architect",
    "developer": "Senior Backend Engineer",
    "reviewer": "Principal Code Reviewer",
    "tester": "QA Automation Engineer",
}