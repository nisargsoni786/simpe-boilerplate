"""Logging configuration using Loguru."""

import sys
import uuid
from pathlib import Path

from loguru import logger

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




