"""Register exception handlers with the FastAPI app. Keeps application.py clean."""

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError as PydanticValidationError

from app.exceptions.base_exception import CustomException


def _format_validation_errors(exc: RequestValidationError | PydanticValidationError) -> list[dict]:
    """Build validation_errors list from Pydantic/Request validation errors."""
    return [
        {"field": " -> ".join(str(loc) for loc in e["loc"]), "message": e["msg"]}
        for e in exc.errors()
    ]


def _handle_request_validation_error(
    _request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Handle FastAPI request validation errors (body/query/path) – 422."""
    formatted = _format_validation_errors(exc)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "message": "Validation error",
            "payload": {"validation_errors": formatted},
            "status": status.HTTP_422_UNPROCESSABLE_ENTITY,
        },
    )


def _handle_pydantic_validation_error(
    _request: Request, exc: PydanticValidationError
) -> JSONResponse:
    """Handle Pydantic ValidationError from model_validate etc. – 422."""
    formatted = _format_validation_errors(exc)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "message": "Validation error",
            "payload": {"validation_errors": formatted},
            "status": status.HTTP_422_UNPROCESSABLE_ENTITY,
        },
    )


def _handle_custom_exception(
    _request: Request, exc: CustomException
) -> JSONResponse:
    """Handle CustomException."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.message,
            "payload": {},
            "status": exc.status_code,
            "detail": exc.detail,
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register CustomException and Pydantic ValidationError handlers on the app."""
    app.add_exception_handler(
        RequestValidationError, _handle_request_validation_error
    )
    app.add_exception_handler(
        PydanticValidationError, _handle_pydantic_validation_error
    )
    app.add_exception_handler(CustomException, _handle_custom_exception)
