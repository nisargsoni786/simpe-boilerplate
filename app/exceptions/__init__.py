"""Handle only CustomException and Pydantic ValidationError."""

from app.exceptions.base_exception import CustomException

__all__ = ["CustomException"]
