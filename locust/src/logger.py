"""
logger.py

This module contains helper functions for logging locust application.
"""

# Standard Imports
import logging

# Configure logger
logger = logging.getLogger(__name__)
logger.propagate = False
logger.setLevel(logging.INFO)

# Create handler
if not logger.handlers:

    handler = logging.StreamHandler()

    # Configure formatter and add to handler
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

def get_logger() -> logging.Logger:
    """
    Function to get initialised logger object.
    """
    return logger