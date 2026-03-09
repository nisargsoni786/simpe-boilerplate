"""Error middleware. CustomException and Pydantic ValidationError are handled in application.py."""

from collections.abc import Callable
from typing import Any

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class ErrorMiddleware(BaseHTTPMiddleware):
    """Pass-through. Exceptions handled only in application exception handlers."""

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Any]
    ) -> Any:
        """Forward request; exception handling is done in app exception handlers."""
        return await call_next(request)
