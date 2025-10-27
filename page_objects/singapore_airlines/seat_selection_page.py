"""
Singapore Airlines Seat Selection Page Object
This module contains the SeatSelectionPage class which represents the seat selection page.
"""

from selenium.webdriver.common.by import By
import time

from page_objects.base_page import BasePage

class SeatSelectionPage(BasePage):
    """
    Page object for the Singapore Airlines seat selection page
    """
    
    # Locators
    LOCATORS = {
        'next_button': (By.CSS_SELECTOR, "div.seatmap_submit input.btn-primary"),
        'insurance_no_radio': (By.XPATH, "//input[@name='insuranceOption' and @value='no']"),
        'addons_next_button': (By.ID, "forced_insurance_bottom_next_button")
    }
    
    def __init__(self, driver, wait_time=10):
        """
        Initialize the seat selection page
        
        Args:
            driver: WebDriver instance
            wait_time: Maximum wait time for WebDriverWait
        """
        super().__init__(driver, wait_time)
    
    def skip_seat_selection(self):
        """
        Skip seat selection and proceed to add-ons
        """
        try:
            # Click next button to skip seat selection
            seat_next_btn = self.find_clickable_element(*self.LOCATORS['next_button'])
            time.sleep(1)
            self.click(seat_next_btn, use_js=True)
            self.logger.info("Seat selection 'Next: Add-Ons' button clicked successfully")
            time.sleep(2)
            
        except Exception as e:
            self.logger.error(f"Error clicking Seat Next button: {e}")
            raise
        
        return self
    
    def decline_insurance(self):
        """
        Decline insurance and proceed to next step
        """
        try:
            # Select 'No' for insurance
            insurance_no_radio = self.find_clickable_element(*self.LOCATORS['insurance_no_radio'])
            time.sleep(1)
            self.click(insurance_no_radio, use_js=True)
            self.logger.info("'No' selected for insurance")
            
            # Click next button
            addons_next_btn = self.find_clickable_element(*self.LOCATORS['addons_next_button'])
            time.sleep(1)
            self.click(addons_next_btn, use_js=True)
            self.logger.info("Add-Ons page 'Next' button clicked successfully")
            time.sleep(2)
            
        except Exception as e:
            self.logger.error(f" Error selecting insurance or clicking Next: {e}")
            raise
        
        # Return the next page in the flow (payment page)
        from page_objects.singapore_airlines.payment_page import PaymentPage
        return PaymentPage(self.driver)