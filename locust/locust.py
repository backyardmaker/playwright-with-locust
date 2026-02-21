"""
locust.py

This module contains locust application code to run load testing using Playwright API.
"""

# Standard Imports
import time

# Third-party Imports
from locust import constant, task
from locust_plugins.users.playwright import PageWithRetry, PlaywrightUser, pw

# Local Application Imports
from src.config import HEADLESS_MODE, WAIT_TIME_BETWEEN_TASK, WEBPAGE_URL
from src.logger import get_logger

# Initialise logger object
logger = get_logger()


class PWUser(PlaywrightUser):

    headless = HEADLESS_MODE
    host = WEBPAGE_URL
    wait_time = constant(WAIT_TIME_BETWEEN_TASK)

    @task
    @pw
    async def browse_webpage(self, page: PageWithRetry) -> None:
        """
        Entrypoint for locust task to browse webpage.
        """
        start_time = time.perf_counter()

        try:
            logger.info("Sending HTTP request")
            response = await page.goto("/")
            await page.wait_for_load_state("networkidle")

            if response:
                logger.info(f"Request Status: {response.status}")
            else:
                raise Exception("No response returned.")

        except Exception as e:
            total_time = (time.perf_counter() - start_time) * 1000

            # Log error
            logger.error("Error occurred (browse_webpage):", str(e))

            self.environment.events.request.fire(
                request_type="HTTP",
                name="browse_webpage_error",
                response_time=total_time,
                response_length=0,
                exception=e,
            )
