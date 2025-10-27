"""
Pytest configuration file
This file contains fixtures and configuration for pytest.
"""

import pytest
import os
import logging
from datetime import datetime
from selenium import webdriver

from utils.driver_factory import DriverFactory
from utils.logger import Logger
from utils.screenshot_util import ScreenshotUtil
from conf.browser_config import DEFAULT_BROWSER, DEFAULT_HEADLESS, DEFAULT_WINDOW_SIZE

# Set up logging
@pytest.fixture(scope="session")
def logger():
    
    return Logger.setup_logger("pytest_session")

# Set up WebDriver
@pytest.fixture(scope="function")
def driver(request, logger):
    
    browser_type = getattr(request, "param", DEFAULT_BROWSER)
    logger.info(f"Setting up {browser_type} WebDriver")
    
    driver = DriverFactory.get_driver(
        browser_type=browser_type,
        headless=DEFAULT_HEADLESS,
        window_size=DEFAULT_WINDOW_SIZE
    )
    
    # Set up screenshot utility
    screenshot_util = ScreenshotUtil(driver)
    
    # Add screenshot utility to driver for easy access
    driver.screenshot_util = screenshot_util
    
    # Yield driver to test
    yield driver
    
    # Teardown
    logger.info("Tearing down WebDriver")
    driver.quit()

# Take screenshot on test failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        try:
            driver = item.funcargs.get("driver")
            if driver:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                screenshot_path = os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    'screenshots',
                    f"failure_{item.name}_{timestamp}.png"
                )
                os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
                driver.save_screenshot(screenshot_path)
                print(f"Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"Failed to take screenshot: {e}")