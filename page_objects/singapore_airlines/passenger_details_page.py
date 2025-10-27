"""
Singapore Airlines Passenger Details Page Object
This module contains the PassengerDetailsPage class which represents the passenger details page.
"""

from selenium.webdriver.common.by import By
import time

from page_objects.base_page import BasePage

class PassengerDetailsPage(BasePage):
    """
    Page object for the Singapore Airlines passenger details page
    """
    
    # Locators
    LOCATORS = {
        'title_dropdown': (By.ID, "personTitle"),
        'title_option_mr': (By.XPATH, "//div[@class='suggest-item']/div/span[text()='Mr']"),
        'first_name_field': (By.ID, "firstName"),
        'last_name_field': (By.ID, "lastName"),
        'email_field': (By.ID, "passengerEmailAddress"),
        'mobile_field': (By.ID, "mobile-number"),
        'next_passenger_button': (By.CSS_SELECTOR, "input.btn.btn-primary[value='NEXT PASSENGER']"),
        'passenger2_container': (By.XPATH, "(//div[contains(@class,'accordion-item')])[2]"),
        'same_contact_checkbox': (By.XPATH, ".//label[@for='use-same-contact']"),
        'next_button': (By.CSS_SELECTOR, "input.btn.btn-primary.next"),
        'confirm_box': (By.CSS_SELECTOR, "div.bsp__lightbox-passenger-confirm-container"),
        'passenger_details_wrap': (By.CSS_SELECTOR, "div.bsp-lightbox-passenger-details-wrap"),
        'passenger_name': (By.CSS_SELECTOR, ".passenger-name strong"),
        'passenger_email': (By.CSS_SELECTOR, ".email-address strong"),
        'confirm_next_button': (By.CSS_SELECTOR, "button.btn-primary-next")
    }
    
    def __init__(self, driver, wait_time=10):
        """
        Initialize the passenger details page
        
        Args:
            driver: WebDriver instance
            wait_time: Maximum wait time for WebDriverWait
        """
        super().__init__(driver, wait_time)
    
    def fill_passenger_details(self, passenger_num=1, title="Mr", first_name="Akash", last_name="Kumar", 
                              email="akashkumar.webdev@gmail.com", mobile="8252472186"):
        """
        Fill passenger details
        
        Args:
            passenger_num: Passenger number (default: 1)
            title: Passenger title (default: Mr)
            first_name: Passenger first name (default: Akash)
            last_name: Passenger last name (default: Kumar)
            email: Passenger email (default: akashkumar.webdev@gmail.com)
            mobile: Passenger mobile number (default: 8252472186)
        """
        try:
            # If passenger 2, open the accordion
            if passenger_num == 2:
                passenger2_container = self.find_element(*self.LOCATORS['passenger2_container'])
                self.scroll_to_element(passenger2_container)
                self.click(passenger2_container, use_js=True)
                time.sleep(0.5)
                
                # Get elements within the container
                title_input = passenger2_container.find_element(By.XPATH, ".//input[@id='personTitle']")
                self.click(title_input, use_js=True)
                time.sleep(0.5)
                mr_option = passenger2_container.find_element(By.XPATH, ".//div[@class='suggest-item']//span[text()='Mr']")
                self.click(mr_option, use_js=True)
                self.logger.info(f"✅ Passenger {passenger_num} Title '{title}' selected")
                
                # Fill first name
                first_name_input = passenger2_container.find_element(By.XPATH, ".//input[@id='firstName']")
                self.input_text(first_name_input, first_name)
                self.logger.info(f"✅ Passenger {passenger_num} First name entered")
                
                # Fill last name
                last_name_input = passenger2_container.find_element(By.XPATH, ".//input[@id='lastName']")
                self.input_text(last_name_input, last_name)
                self.logger.info(f"✅ Passenger {passenger_num} Last name entered")
                
                # Use same contact as Passenger 1
                same_contact_label = passenger2_container.find_element(By.XPATH, ".//label[@for='use-same-contact']")
                self.click(same_contact_label, use_js=True)
                self.logger.info(f"✅ 'Use same contact as Passenger 1' checkbox ticked for Passenger {passenger_num}")
                
            else:
                # Select title
                title_input = self.find_clickable_element(*self.LOCATORS['title_dropdown'])
                self.scroll_to_element(title_input, center=True)
                self.click(title_input, use_js=True)
                time.sleep(1)
                
                mr_option = self.find_clickable_element(*self.LOCATORS['title_option_mr'])
                self.click(mr_option, use_js=True)
                self.logger.info(f"✅ Title '{title}' selected")
                time.sleep(1)
                
                # Fill first name
                first_name_input = self.find_clickable_element(*self.LOCATORS['first_name_field'])
                self.input_text(first_name_input, first_name)
                self.logger.info("✅ First name filled")
                time.sleep(0.5)
                
                # Fill last name
                last_name_input = self.find_clickable_element(*self.LOCATORS['last_name_field'])
                self.input_text(last_name_input, last_name)
                self.logger.info("✅ Last name filled")
                time.sleep(0.5)
                
                # Fill email
                email_input = self.find_clickable_element(*self.LOCATORS['email_field'])
                self.input_text(email_input, email)
                self.logger.info("✅ Email filled")
                time.sleep(0.5)
                
                # Fill mobile
                mobile_input = self.find_clickable_element(*self.LOCATORS['mobile_field'])
                self.input_text(mobile_input, mobile)
                self.logger.info("✅ Mobile number filled")
                time.sleep(0.5)
                
                # Click next passenger
                next_passenger_btn = self.find_clickable_element(*self.LOCATORS['next_passenger_button'])
                self.click(next_passenger_btn, use_js=True)
                self.logger.info("✅ 'NEXT PASSENGER' button clicked")
                time.sleep(2)
                
        except Exception as e:
            self.logger.error(f"⚠️ Error filling passenger {passenger_num} details: {e}")
            raise
        
        return self
    
    def proceed_to_seat_selection(self):
        """
        Proceed to seat selection
        """
        try:
            # Click next button
            next_button = self.find_clickable_element(*self.LOCATORS['next_button'])
            self.scroll_to_element(next_button)
            self.click(next_button)
            self.logger.info("✅ NEXT button clicked successfully")
            time.sleep(2)
            
            # Handle passenger confirmation lightbox
            confirm_box = self.wait_for_element_visible(*self.LOCATORS['confirm_box'])
            
            # Log passenger details
            passenger_wraps = confirm_box.find_elements(By.CSS_SELECTOR, "div.bsp-lightbox-passenger-details-wrap")
            for i, wrap in enumerate(passenger_wraps, start=1):
                name = wrap.find_element(By.CSS_SELECTOR, ".passenger-name strong").text
                email = wrap.find_element(By.CSS_SELECTOR, ".email-address strong").text
                self.logger.info(f"Passenger {i}: {name} | Email: {email}")
            
            # Click next button in confirmation box
            next_btn = confirm_box.find_element(By.CSS_SELECTOR, "button.btn-primary-next")
            self.click(next_btn, use_js=True)
            time.sleep(1)
            self.logger.info("✅ Next button clicked successfully")
            
        except Exception as e:
            self.logger.error(f"⚠️ Error proceeding to seat selection: {e}")
            raise
        
        # Return the next page in the flow
        from page_objects.singapore_airlines.seat_selection_page import SeatSelectionPage
        return SeatSelectionPage(self.driver)