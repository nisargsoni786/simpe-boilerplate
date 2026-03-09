"""Health check controller. Class-based routes using fastapi_utils.cbv."""

from fastapi import APIRouter
from fastapi_utils.cbv import cbv

from loguru import logger
from app.schemas.health_response import HealthResponse
from app.web.health.service import HealthService

health_router = APIRouter(tags=["Health"])


@cbv(health_router)
class HealthController:
    """
    Controller for health-related HTTP endpoints.

    Provides GET /health for load balancers and monitoring.
    """

    @health_router.get("/health", response_model=HealthResponse)
    def health(self) -> HealthResponse:
        """
        Return 200 with health status.

        Returns:
            HealthResponse: status, message, version.
        """
        logger.info("Health check requested")
        return HealthService.get_health()
