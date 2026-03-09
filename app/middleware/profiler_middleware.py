"""Profiler middleware: request_id, process time, and response headers."""

import time
import uuid
from collections.abc import Callable
from typing import Any

from fastapi import Request
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware


class ProfilerMiddleware(BaseHTTPMiddleware):
    """
    Middleware that:
    1. Adds request_id to track execution (request.state and logs)
    2. Logs processing time and sets X-Process-Time, X-Request-ID on response
    3. Logs a warning if request takes >= 2 seconds
    """

    async def dispatch(
        self, request: Request, call_next: Callable[[Request], Any]
    ) -> Any:
        request_id = str(uuid.uuid4())
        start_time = time.time()
        try:
            with logger.contextualize(request_id=request_id, trace_id=request_id):
                request.state.request_id = request_id
                response = await call_next(request)
                process_time = time.time() - start_time
                response.headers["X-Process-Time"] = str(process_time)
                response.headers["X-Request-ID"] = request_id
                if process_time >= 2:
                    logger.warning(
                        f"RequestID: {request_id} taking more than 2 seconds. "
                        "Please review the code."
                    )
                return response
        except Exception as exc:
            process_time = time.time() - start_time
            with logger.contextualize(request_id=request_id):
                logger.exception(
                    f"RequestID: {request_id} failed after {process_time:.3f}s"
                )
            raise exc
