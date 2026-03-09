"""Custom exception for application errors. Handle only this and Pydantic ValidationError."""


class CustomException(Exception):
    """Single custom exception with message, status_code, and optional detail."""

    def __init__(
        self, message: str, status_code: int, detail: str = ""
    ) -> None:
        """
        Initialize the exception.

        Args:
            message: User-facing message.
            status_code: HTTP status code.
            detail: Optional extra detail (defaults to message).
        """
        self.message = message
        self.status_code = status_code
        self.detail = detail or message
        super().__init__(self.message)

    def __str__(self) -> str:
        """Return the message."""
        return self.message
