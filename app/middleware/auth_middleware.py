"""Authentication middleware. Empty pass-through; add JWT/session logic here."""

from collections.abc import Callable
from typing import Any

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class AuthMiddleware(BaseHTTPMiddleware):
    """Placeholder auth middleware. Forwards all requests; add validation as needed."""

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Any]
    ) -> Any:
        """Pass request to next handler. Add token validation and request.state here."""
        return await call_next(request)
