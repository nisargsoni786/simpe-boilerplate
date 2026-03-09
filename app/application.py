"""FastAPI application setup and configuration."""

import sys
from typing import Any

from loguru import logger
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

from app.exceptions.handlers import register_exception_handlers
from app.middleware.auth_middleware import AuthMiddleware
from app.middleware.error_middleware import ErrorMiddleware
from app.middleware.profiler_middleware import ProfilerMiddleware
from app.web.routes import api_router, health_router
from app.settings import settings




logger.remove()

logger.add(
    sys.stdout,
    format=(
        "<green>[{time:YYYY-MM-DD HH:mm:ss.SSS}]</green> "
        "<level>[{level: <8}]</level> "
        "<cyan>[{extra[trace_id]}]</cyan> "
        "<yellow>[{name}:{function}:{line}]</yellow> - <level>{message}</level>"
    ),
    level=settings.LOG_LEVEL,
    colorize=True,
    backtrace=True,
    diagnose=True,
)




class SilksAPI:
    """Main FastAPI application class."""

    app: FastAPI | None = None

    @classmethod
    def get_app(cls) -> FastAPI:
        """Create and return the configured FastAPI application."""
        env = settings.ENVIRONMENT
        app = FastAPI(
            title="Silks API",
            description="Silks backend API",
            version="0.1.0",
            openapi_url="/api/openapi.json" if env == "dev" else None,
            docs_url="/api/docs" if env == "dev" else None,
        )

        register_exception_handlers(app)

        def _configure_middleware(app_inner: FastAPI) -> None:
            app_inner.add_middleware(AuthMiddleware)
            app_inner.add_middleware(ErrorMiddleware)
            app_inner.add_middleware(ProfilerMiddleware)

        def _configure_routes(app_inner: FastAPI) -> None:
            app_inner.include_router(health_router)
            app_inner.include_router(api_router, prefix=settings.API_V1_PREFIX)



        _configure_middleware(app)
        _configure_routes(app)

        def custom_openapi() -> dict[str, Any]:
            if app.openapi_schema:
                return app.openapi_schema
            openapi_schema = get_openapi(
                title=app.title,
                version=app.version,
                description=app.description or "",
                routes=app.routes,
            )
            app.openapi_schema = openapi_schema
            return app.openapi_schema

        app.openapi = custom_openapi
        return app
