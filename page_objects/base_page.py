# Base Page module for all page objects
# This module contains the BasePage class which is the parent class for all page objects.
# It provides common methods and properties that all pages share.

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time
import logging

class BasePage:
   
    
    def __init__(self, driver, wait_time=10):
        
        self.driver = driver
        self.wait = WebDriverWait(self.driver, wait_time)
        self.actions = ActionChains(self.driver)
        self.logger = logging.getLogger(__name__)
    
    def visit(self, url):
        
        self.driver.get(url)
        self.logger.info(f"Navigated to URL: {url}")
    
    def find_element(self, locator_type, locator_value, wait_time=None):
        
        wait = WebDriverWait(self.driver, wait_time) if wait_time else self.wait
        return wait.until(EC.presence_of_element_located((locator_type, locator_value)))
    
    def find_clickable_element(self, locator_type, locator_value, wait_time=None):
        
        wait = WebDriverWait(self.driver, wait_time) if wait_time else self.wait
        return wait.until(EC.element_to_be_clickable((locator_type, locator_value)))
    
    def find_elements(self, locator_type, locator_value):
        
        return self.wait.until(EC.presence_of_all_elements_located((locator_type, locator_value)))
    
    def click(self, element, use_js=False):
        try:
            if use_js:
                self.driver.execute_script("arguments[0].click();", element)
            else:
                element.click()
        except Exception as e:
            self.logger.error(f"Error clicking element: {e}")
            # Fallback to JavaScript click
            self.driver.execute_script("arguments[0].click();", element)
    
    def input_text(self, element, text, clear_first=True):
        
        try:
            if clear_first:
                element.clear()
            element.send_keys(text)
        except Exception as e:
            self.logger.error(f"Error inputting text: {e}")
            # Fallback to JavaScript
            if clear_first:
                self.driver.execute_script("arguments[0].value = '';", element)
            self.driver.execute_script(f"arguments[0].value = '{text}';", element)
            self.driver.execute_script("arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", element)
    
    def scroll_to_element(self, element, center=False):
        
        if center:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        else:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def wait_for_element_visible(self, locator_type, locator_value, wait_time=None):
       
        wait = WebDriverWait(self.driver, wait_time) if wait_time else self.wait
        return wait.until(EC.visibility_of_element_located((locator_type, locator_value)))
    
    def wait_for_element_invisible(self, locator_type, locator_value, wait_time=None):
        
        wait = WebDriverWait(self.driver, wait_time) if wait_time else self.wait
        return wait.until(EC.invisibility_of_element_located((locator_type, locator_value)))
    
    def select_dropdown_option(self, dropdown_element, option_text, option_locator=None):
       
        self.click(dropdown_element, use_js=True)
        time.sleep(1)  # Wait for dropdown to open
        
        if option_locator:
            option = self.find_clickable_element(*option_locator)
        else:
            option = self.find_clickable_element(By.XPATH, f"//div[contains(@class,'suggest-item')]//span[text()='{option_text}']")
        
        self.click(option, use_js=True)
    
    def is_element_present(self, locator_type, locator_value, wait_time=3):
       
        try:
            WebDriverWait(self.driver, wait_time).until(
                EC.presence_of_element_located((locator_type, locator_value))
            )
            return True
        except:
            return False