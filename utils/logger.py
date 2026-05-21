"""Centralized structured logging configuration."""

import logging
import sys

from pythonjsonlogger import jsonlogger

from config.settings import settings


def get_logger(name: str) -> logging.Logger:
    """
    Configure and return structured logger.

    Args:
        name: Logger name.

    Returns:
        logging.Logger
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(settings.LOG_LEVEL)

    handler = logging.StreamHandler(sys.stdout)

    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.propagate = False

    return logger