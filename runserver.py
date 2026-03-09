"""Run the FastAPI application using uvicorn."""

import uvicorn

from app.settings import settings


def main() -> None:
    """Run the FastAPI application using uvicorn.

    Uses host, port, and reload from settings. Application is loaded
    via factory: app.application:SilksAPI.get_app.
    """
    uvicorn.run(
        "app.application:SilksAPI.get_app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        factory=True,
        access_log=False,
    )


if __name__ == "__main__":
    main()
