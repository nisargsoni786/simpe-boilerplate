"""Health check service. Returns health status for the app."""

from loguru import logger
from app.schemas.health_response import HealthResponse
from app.settings import settings


class HealthService:
    """Service for health check logic."""

    @staticmethod
    def get_health() -> HealthResponse:
        """
        Build health response with status, message, and version.

        Returns:
            HealthResponse: Health payload for GET /health.
        """
        logger.info("Getting health status")
        return HealthResponse(
            status="healthy",
            message=f"{settings.APP_NAME} is running",
            version="0.1.0",
        )
