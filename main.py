"""Application entrypoint."""

from fastapi import FastAPI

from api.routes import router

from utils.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title=(
        "AI Software Engineering Team"
    ),
    version="1.0.0",
)

app.include_router(router)

logger.info(
    "Application initialized"
)