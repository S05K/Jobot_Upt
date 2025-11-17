import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = "logs"
LOG_FILE = "app.log"

# Create logs directory if not exists
os.makedirs(LOG_DIR, exist_ok=True)

def get_logger(name: str):
    """
    Returns a configured logger instance.
    Usage:
        logger = get_logger(__name__)
    """
    logger = logging.getLogger(name)

    # Prevent duplicate handlers in Django/FastAPI/Gunicorn reload
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # ---------------------
    # Formatter
    # ---------------------
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s:%(lineno)d] --> %(message)s"
    )

    # ---------------------
    # Console Handler
    # ---------------------
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # ---------------------
    # Rotating File Handler
    # ---------------------
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, LOG_FILE),
        maxBytes=5 * 1024 * 1024,  # 5 MB per file
        backupCount=5,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # Add handlers
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.propagate = False
    return logger
