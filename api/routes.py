"""Application API routes."""

from fastapi import APIRouter
from fastapi import HTTPException

from models.request_models import (
    ProjectGenerationRequest,
)

from models.response_models import (
    AgentResult,
    ProjectGenerationResponse,
)

from services.crew_service import (
    CrewService,
)

from utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter()


@router.get("/health")
async def health_check() -> dict:
    """
    Health check endpoint.

    Returns:
        Health status.
    """

    return {
        "status": "healthy",
    }


@router.post(
    "/generate",
    response_model=ProjectGenerationResponse,
)
async def generate_project(
    request: ProjectGenerationRequest,
):
    """
    Generate AI software project.

    Args:
        request: Incoming project request.

    Returns:
        Project generation response.
    """

    try:
        logger.info(
            "Received project generation request",
            extra={
                "project_name": request.project_name,
            },
        )

        result = CrewService.execute(
            project_name=request.project_name,
            project_description=(
                request.project_description
            ),
            tech_stack=request.tech_stack,
            additional_requirements=(
                request.additional_requirements
            ),
        )

        response = ProjectGenerationResponse(
            success=True,
            project_name=request.project_name,
            results=[
                AgentResult(
                    agent_name="CrewAI Workflow",
                    status="completed",
                    output=str(result),
                )
            ],
        )

        logger.info(
            "Project generation completed"
        )

        return response

    except Exception as exc:
        logger.exception(
            "Project generation failed"
        )

        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc