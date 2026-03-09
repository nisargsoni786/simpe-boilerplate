"""Health check response schema."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Response body for GET /health."""

    status: str = Field(description="Service status, e.g. healthy or ok")
    message: str = Field(description="Human-readable health message")
    version: str = Field(description="Application version")
