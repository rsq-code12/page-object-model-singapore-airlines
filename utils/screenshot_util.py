"""
Screenshot Utility module
This module provides functionality for capturing screenshots during test execution.
"""

import os
import time
from datetime import datetime
import logging

class ScreenshotUtil:
    """
    Utility class for capturing screenshots
    """
    
    def __init__(self, driver, screenshot_dir=None):
        
        self.driver = driver
        self.logger = logging.getLogger(__name__)
        
        if screenshot_dir is None:
            project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            self.screenshot_dir = os.path.join(project_root, 'screenshots')
        else:
            self.screenshot_dir = screenshot_dir
        
        os.makedirs(self.screenshot_dir, exist_ok=True)
    
    def capture_screenshot(self, name=None):
        
        try:
            if name is None:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                name = f"screenshot_{timestamp}"
            
            # Ensure filename is valid
            name = name.replace(' ', '_').replace('/', '_').replace('\\', '_')
            
            # Add timestamp to ensure uniqueness
            timestamp = int(time.time())
            filename = f"{name}_{timestamp}.png"
            filepath = os.path.join(self.screenshot_dir, filename)
            
            self.driver.save_screenshot(filepath)
            self.logger.info(f"Screenshot saved: {filepath}")
            
            return filepath
        except Exception as e:
            self.logger.error(f"Failed to capture screenshot: {e}")
            return None
    
    def capture_element_screenshot(self, element, name=None):
        
        try:
            # Scroll element into view
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)  # Allow time for scrolling
            
            # Capture screenshot
            return self.capture_screenshot(name)
        except Exception as e:
            self.logger.error(f"Failed to capture element screenshot: {e}")
            return None