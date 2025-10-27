"""
Singapore Airlines Flight Results Page Object
This module contains the FlightResultsPage class which represents the flight results page.
"""

from selenium.webdriver.common.by import By
import time

from page_objects.base_page import BasePage

class FlightResultsPage(BasePage):
    """
    Page object for the Singapore Airlines flight results page
    """
    
    # Locators
    LOCATORS = {
        'price_sort_button': (By.CSS_SELECTOR, "a.sort-price"),
        'flight_prices': (By.CSS_SELECTOR, "div.flight-price"),
        'price_currency': (By.CSS_SELECTOR, "span.from"),
        'price_main': (By.CSS_SELECTOR, "span.price"),
        'price_cents': (By.CSS_SELECTOR, "span.price-cent"),
        'price_per_adult': (By.CSS_SELECTOR, "span.adult"),
        'business_class_button': (By.CSS_SELECTOR, "button.cabin-class-business"),
        'select_button': (By.CSS_SELECTOR, "a.btn-price span.ie-copy"),
        'proceed_button': (By.CSS_SELECTOR, "div.select-flight__fare-button-group button.btn.btn-primary")
    }
    
    def __init__(self, driver, wait_time=10):
        """
        Initialize the flight results page
        
        Args:
            driver: WebDriver instance
            wait_time: Maximum wait time for WebDriverWait
        """
        super().__init__(driver, wait_time)
    
    def sort_by_price(self):
        """
        Sort flights by price
        """
        price_sort = self.find_clickable_element(*self.LOCATORS['price_sort_button'])
        self.click(price_sort, use_js=True)
        time.sleep(3)  # Wait for sorting to apply
        self.logger.info("✅ Sorted by Price")
        return self
    
    def get_flight_prices(self):
        """
        Get all flight prices
        
        Returns:
            list: List of flight price information
        """
        prices_elements = self.find_elements(*self.LOCATORS['flight_prices'])
        flight_prices = []
        
        self.logger.info("✈️ Flight Prices:")
        for idx, price_elem in enumerate(prices_elements, start=1):
            try:
                from_currency = price_elem.find_element(By.CSS_SELECTOR, "span.from").text
                price_main = price_elem.find_element(By.CSS_SELECTOR, "span.price").text.split('.')[0]
                price_cents = price_elem.find_element(By.CSS_SELECTOR, "span.price-cent").text
                per_adult = price_elem.find_element(By.CSS_SELECTOR, "span.adult").text
                
                price_info = {
                    'index': idx,
                    'currency': from_currency,
                    'price_main': price_main,
                    'price_cents': price_cents,
                    'per_adult': per_adult,
                    'full_text': f"Flight {idx}: {from_currency} {price_main}.{price_cents} {per_adult}"
                }
                
                flight_prices.append(price_info)
                self.logger.info(price_info['full_text'])
                
            except Exception as e:
                self.logger.error(f"⚠️ Error reading flight {idx} price: {e}")
        
        return flight_prices
    
    def select_business_class_flight(self, flight_index=1):
        """
        Select a business class flight
        
        Args:
            flight_index: Index of the flight to select (default: 1 for first flight)
        """
        try:
            # Click business class button
            business_flight_btn = self.find_clickable_element(*self.LOCATORS['business_class_button'])
            self.click(business_flight_btn, use_js=True)
            time.sleep(2)
            self.logger.info("✅ Business class flight clicked")
            
            # Click select button
            select_btn = self.find_clickable_element(*self.LOCATORS['select_button'])
            self.click(select_btn, use_js=True)
            time.sleep(2)
            self.logger.info("✅ 'Select' button clicked, flight selected")
            
        except Exception as e:
            self.logger.error(f"⚠️ Error selecting flight: {e}")
            raise
        
        return self
    
    def proceed_to_passenger_details(self):
        """
        Click the proceed button to go to passenger details
        """
        try:
            # Locate and click proceed button
            proceed_btn = self.find_element(*self.LOCATORS['proceed_button'])
            self.scroll_to_element(proceed_btn, center=True)
            time.sleep(0.5)
            
            self.click(proceed_btn, use_js=True)
            self.logger.info("✅ 'Proceed' button clicked successfully")
            time.sleep(2)
            
        except Exception as e:
            self.logger.error(f"⚠️ Error clicking 'Proceed' button: {e}")
            raise
        
        # Return the next page in the flow
        from page_objects.singapore_airlines.passenger_details_page import PassengerDetailsPage
        return PassengerDetailsPage(self.driver)