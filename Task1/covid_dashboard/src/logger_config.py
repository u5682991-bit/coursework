"""
Logging configuration module.
Sets up file and console logging handlers.
"""

import logging
import sys
from pathlib import Path
from .config import LOG_FILE, USER_ACTIVITY_LOG, LOG_LEVEL, LOG_FORMAT


def setup_logging():
    """
    Configure application logging.
    Creates handlers for file output and console display.
    """
    # Create formatters
    detailed_formatter = logging.Formatter(
        fmt=LOG_FORMAT,
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    simple_formatter = logging.Formatter(
        '%(levelname)s - %(message)s'
    )
    
    # Root logger configuration
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, LOG_LEVEL))
    
    # Remove existing handlers to avoid duplicates
    root_logger.handlers.clear()
    
    # File handler for general application logs
    file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(detailed_formatter)
    root_logger.addHandler(file_handler)
    
    # Console handler for user feedback
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(simple_formatter)
    root_logger.addHandler(console_handler)
    
    # Log setup complete
    logging.info(f"Logging initialized: {LOG_FILE}")
    
    return root_logger


def get_user_activity_logger():
    """
    Get logger for user activity tracking.
    Records user actions to separate log file.
    """
    logger = logging.getLogger('user_activity')
    logger.setLevel(logging.INFO)
    
    # Avoid adding handlers multiple times
    if not logger.handlers:
        # File handler for user activity log
        activity_handler = logging.FileHandler(USER_ACTIVITY_LOG, encoding='utf-8')
        activity_handler.setLevel(logging.INFO)
        
        # User activity format
        activity_formatter = logging.Formatter(
            '%(asctime)s - USER_ACTION - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        activity_handler.setFormatter(activity_formatter)
        logger.addHandler(activity_handler)
        
        # Also log to main log file
        logger.addHandler(logging.getLogger().handlers[0])
    
    return logger


def log_user_action(action: str, details: str = ""):
    """
    Log user action with optional details.
    """
    activity_logger = get_user_activity_logger()
    message = f"{action}"
    if details:
        message += f" - {details}"
    activity_logger.info(message)


# Initialize logging when module is imported
setup_logging()
