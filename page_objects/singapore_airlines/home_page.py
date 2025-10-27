"""
Singapore Airlines Home Page Object
This module contains the HomePage class which represents the Singapore Airlines home page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from datetime import datetime, timedelta
import time

from page_objects.base_page import BasePage

class HomePage(BasePage):
    """
    Page object for the Singapore Airlines home page
    """
    
    # URL
    URL = "https://www.singaporeair.com/en_UK/in/home#/book/bookflight"
    
    # Locators
    LOCATORS = {
        'one_way_radio': (By.ID, "tripType1"),
        'from_field': (By.ID, "flightOrigin1"),
        'to_field': (By.ID, "bookFlightDestination"),
        'depart_date_field': (By.ID, "departDate1"),
        'one_way_checkbox': (By.CSS_SELECTOR, "label[for='oneway_id']"),
        'cabin_class_dropdown': (By.NAME, "cabinClass"),
        'business_class_option': (By.XPATH, "//div[@class='suggestions']//span[text()='Business']"),
        'passengers_field': (By.ID, "flightPassengers1"),
        'add_adult_button': (By.CSS_SELECTOR, "button.btn--image_icon.input__number--ticker-plus"),
        'adult_count': (By.CSS_SELECTOR, "div.input__number--ticker-number"),
        'search_button': (By.ID, "submitbtn")
    }
    
    def __init__(self, driver, wait_time=10):
        """
        Initialize the home page
        
        Args:
            driver: WebDriver instance
            wait_time: Maximum wait time for WebDriverWait
        """
        super().__init__(driver, wait_time)
    
    def load(self):
        """
        Load the home page
        """
        self.visit(self.URL)
        time.sleep(2)  # Wait for page to load
        return self
    
    def select_one_way_trip(self):
        """
        Select one-way trip option
        """
        try:
            one_way_radio = self.find_clickable_element(*self.LOCATORS['one_way_radio'])
            self.click(one_way_radio, use_js=True)
            time.sleep(1)
            self.logger.info("✅ One-way trip selected (radio button)")
        except Exception as e:
            self.logger.warning(f"⚠️ One-way radio button not found, continuing: {e}")
        return self
    
    def set_from_destination(self, from_code="SIN"):
        """
        Set the 'From' destination
        
        Args:
            from_code: Airport code for departure (default: SIN for Singapore)
        """
        try:
            from_input = self.find_clickable_element(*self.LOCATORS['from_field'])
            self.scroll_to_element(from_input)
            time.sleep(1)
            
            self.click(from_input, use_js=True)
            time.sleep(1)
            
            self.input_text(from_input, from_code)
            time.sleep(1)
            from_input.send_keys(Keys.ARROW_DOWN)
            from_input.send_keys(Keys.ENTER)
            time.sleep(0.5)
            self.logger.info("✅ 'From' field filled")
        except Exception as e:
            self.logger.error(f"⚠️ Error filling 'From' field: {e}")
            # Try alternative approach
            try:
                from_input = self.driver.find_element(*self.LOCATORS['from_field'])
                self.driver.execute_script(f"arguments[0].value = '{from_code}';", from_input)
                self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", from_input)
                time.sleep(1)
                self.logger.info("✅ 'From' field filled using alternative method")
            except Exception as e2:
                self.logger.error(f"❌ Failed to fill 'From' field: {e2}")
                raise
        return self
    
    def set_to_destination(self, to_code="LON"):
        """
        Set the 'To' destination
        
        Args:
            to_code: Airport code for arrival (default: LON for London)
        """
        try:
            to_input = self.find_clickable_element(*self.LOCATORS['to_field'])
            self.scroll_to_element(to_input)
            time.sleep(1)
            
            self.click(to_input, use_js=True)
            time.sleep(1)
            
            self.input_text(to_input, to_code)
            time.sleep(1)
            to_input.send_keys(Keys.ARROW_DOWN)
            to_input.send_keys(Keys.ENTER)
            time.sleep(0.5)
            self.logger.info("✅ 'To' field filled")
        except Exception as e:
            self.logger.error(f"⚠️ Error filling 'To' field: {e}")
            # Try alternative approach
            try:
                to_input = self.driver.find_element(*self.LOCATORS['to_field'])
                self.driver.execute_script(f"arguments[0].value = '{to_code}';", to_input)
                self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", to_input)
                time.sleep(1)
                self.logger.info("✅ 'To' field filled using alternative method")
            except Exception as e2:
                self.logger.error(f"❌ Failed to fill 'To' field: {e2}")
                raise
        return self
    
    def set_departure_date(self, days_from_now=10):
        """
        Set the departure date
        
        Args:
            days_from_now: Number of days from today (default: 10)
        """
        # Open calendar
        depart_input = self.find_clickable_element(*self.LOCATORS['depart_date_field'])
        self.click(depart_input)
        time.sleep(1)
        
        # Tick one-way checkbox inside calendar
        try:
            one_way_label = self.find_clickable_element(*self.LOCATORS['one_way_checkbox'])
            self.click(one_way_label, use_js=True)
            time.sleep(0.5)
            self.logger.info("✅ One-way checkbox ticked via label")
        except Exception as e:
            self.logger.warning(f"⚠️ One-way checkbox label not found, continuing: {e}")
        
        # Select date
        departure_date = datetime.now() + timedelta(days=days_from_now)
        departure_str = departure_date.strftime("%Y-%m-%d")
        date_locator = (By.XPATH, f"//li[@date-data='{departure_str}']")
        
        depart_date_element = self.find_clickable_element(*date_locator)
        self.click(depart_date_element)
        time.sleep(0.5)
        self.logger.info(f"✅ Departure date selected: {departure_str}")
        
        return self
    
    def select_cabin_class(self, cabin_class="Business"):
        """
        Select the cabin class
        
        Args:
            cabin_class: Cabin class to select (default: Business)
        """
        cabin_input = self.find_clickable_element(*self.LOCATORS['cabin_class_dropdown'])
        self.scroll_to_element(cabin_input)
        self.click(cabin_input, use_js=True)
        time.sleep(2)
        
        business_option = self.find_clickable_element(*self.LOCATORS['business_class_option'])
        self.click(business_option, use_js=True)
        time.sleep(2)
        self.logger.info(f"✅ Cabin Class selected: {cabin_class}")
        
        return self
    
    def set_passengers(self, adults=2):
        """
        Set the number of passengers
        
        Args:
            adults: Number of adult passengers (default: 2)
        """
        try:
            # Open passengers dropdown
            passengers_input = self.find_element(*self.LOCATORS['passengers_field'])
            self.scroll_to_element(passengers_input)
            time.sleep(0.5)
            
            # Focus and click
            self.driver.execute_script("arguments[0].focus();", passengers_input)
            time.sleep(0.3)
            self.actions.move_to_element(passengers_input).click().perform()
            time.sleep(1.5)
            self.logger.info("✅ Passengers dropdown opened")
            
            # Increase adult count
            current_adults = 1  # Default is 1
            while current_adults < adults:
                add_adult_btn = self.find_clickable_element(*self.LOCATORS['add_adult_button'])
                self.click(add_adult_btn, use_js=True)
                time.sleep(1)
                current_adults += 1
                self.logger.info("✅ Adult count increased by 1")
            
            # Verify count
            adult_count = self.find_element(*self.LOCATORS['adult_count']).text
            self.logger.info(f"👨 Adults selected: {adult_count}")
            
        except Exception as e:
            self.logger.error(f"⚠️ Error while setting passengers: {e}")
        
        return self
    
    def search_flights(self):
        """
        Click the search button to search for flights
        """
        search_btn = self.find_clickable_element(*self.LOCATORS['search_button'])
        self.click(search_btn, use_js=True)
        self.logger.info("✅ Search button clicked, waiting for results page")
        time.sleep(20)  # Wait for results page to load
        
        # Return the next page in the flow
        from page_objects.singapore_airlines.flight_results_page import FlightResultsPage
        return FlightResultsPage(self.driver)