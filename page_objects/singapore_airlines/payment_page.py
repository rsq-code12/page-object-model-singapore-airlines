"""
Singapore Airlines Payment Page Object
This module contains the PaymentPage class which represents the payment page.
"""

from selenium.webdriver.common.by import By
import time

from page_objects.base_page import BasePage

class PaymentPage(BasePage):
    """
    Page object for the Singapore Airlines payment page
    """
    
    # Locators
    LOCATORS = {
        'payment_header': (By.CSS_SELECTOR, "h1.payment-header"),
        'booking_summary': (By.CSS_SELECTOR, "div.booking-summary")
    }
    
    def __init__(self, driver, wait_time=10):
        """
        Initialize the payment page
        
        Args:
            driver: WebDriver instance
            wait_time: Maximum wait time for WebDriverWait
        """
        super().__init__(driver, wait_time)
    
    def verify_payment_page_loaded(self):
        """
        Verify that the payment page has loaded successfully
        
        Returns:
            bool: Whether the payment page has loaded
        """
        try:
            self.wait_for_element_visible(*self.LOCATORS['payment_header'])
            self.logger.info("✅ Payment page loaded successfully")
            return True
        except Exception as e:
            self.logger.error(f"❌ Payment page not loaded: {e}")
            return False
    
    def get_booking_summary(self):
        """
        Get the booking summary information
        
        Returns:
            dict: Booking summary information
        """
        try:
            summary_element = self.find_element(*self.LOCATORS['booking_summary'])
            summary_text = summary_element.text
            self.logger.info(f"Booking summary retrieved: {summary_text}")
            return {'summary_text': summary_text}
        except Exception as e:
            self.logger.error(f"Could not retrieve booking summary: {e}")
            return {'summary_text': 'Not available'}
    
    def close_browser(self):
        """
        Close the browser
        """
        time.sleep(5)  # Wait a bit before closing
        self.driver.quit()
        self.logger.info("Browser closed")