"""
WebDriver Factory module
This module provides functionality for creating and managing WebDriver instances.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
import logging

class DriverFactory:
    """
    Factory class for creating WebDriver instances
    """
    
    @staticmethod
    def get_driver(browser_type="chrome", headless=False, window_size=(1920, 1080)):
        """
        Get a WebDriver instance based on the specified browser type
        
        Args:
            browser_type: Type of browser (chrome, firefox, edge) (default: chrome)
            headless: Whether to run in headless mode (default: False)
            window_size: Window size as tuple (width, height) (default: (1920, 1080))
            
        Returns:
            WebDriver: Configured WebDriver instance
        """
        logger = logging.getLogger(__name__)
        
        browser_type = browser_type.lower()
        
        if browser_type == "chrome":
            return DriverFactory._get_chrome_driver(headless, window_size)
        elif browser_type == "firefox":
            return DriverFactory._get_firefox_driver(headless, window_size)
        elif browser_type == "edge":
            return DriverFactory._get_edge_driver(headless, window_size)
        else:
            logger.warning(f"Unsupported browser type: {browser_type}. Defaulting to Chrome.")
            return DriverFactory._get_chrome_driver(headless, window_size)
    
    @staticmethod
    def _get_chrome_driver(headless, window_size):
        """
        Get a Chrome WebDriver instance
        
        Args:
            headless: Whether to run in headless mode
            window_size: Window size as tuple (width, height)
            
        Returns:
            WebDriver: Configured Chrome WebDriver instance
        """
        options = ChromeOptions()
        
        if headless:
            options.add_argument("--headless")
        
        options.add_argument("--disable-gpu")
        options.add_argument(f"--window-size={window_size[0]},{window_size[1]}")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        return webdriver.Chrome(options=options)
    
    @staticmethod
    def _get_firefox_driver(headless, window_size):
        """
        Get a Firefox WebDriver instance
        
        Args:
            headless: Whether to run in headless mode
            window_size: Window size as tuple (width, height)
            
        Returns:
            WebDriver: Configured Firefox WebDriver instance
        """
        options = FirefoxOptions()
        
        if headless:
            options.add_argument("--headless")
        
        options.add_argument(f"--width={window_size[0]}")
        options.add_argument(f"--height={window_size[1]}")
        
        return webdriver.Firefox(options=options)
    
    @staticmethod
    def _get_edge_driver(headless, window_size):
        """
        Get an Edge WebDriver instance
        
        Args:
            headless: Whether to run in headless mode
            window_size: Window size as tuple (width, height)
            
        Returns:
            WebDriver: Configured Edge WebDriver instance
        """
        options = EdgeOptions()
        
        if headless:
            options.add_argument("--headless")
        
        options.add_argument("--disable-gpu")
        options.add_argument(f"--window-size={window_size[0]},{window_size[1]}")
        options.add_argument("--no-sandbox")
        
        return webdriver.Edge(options=options)