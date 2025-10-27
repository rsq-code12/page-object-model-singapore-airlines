from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
from datetime import datetime, timedelta

# --- Chrome setup ---
chrome_options = Options()
# chrome_options.add_argument("--headless=new")  # Uncomment for headless
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 30)

# --- Open Singapore Airlines page ---
driver.get("https://www.singaporeair.com/en_UK/in/home#/book/bookflight")
time.sleep(5)  # Page load wait

# --- Fill 'From' field ---
from_input = wait.until(EC.element_to_be_clickable((By.ID, "flightOrigin1")))
from_input.click()
from_input.clear()
from_input.send_keys("SIN")  # Singapore
time.sleep(2)
from_input.send_keys(Keys.ARROW_DOWN)
time.sleep(1)
from_input.send_keys(Keys.ENTER)
print("✅ 'From' field filled")

# --- Fill 'To' field ---
to_input = wait.until(EC.element_to_be_clickable((By.ID, "bookFlightDestination")))
to_input.click()
to_input.clear()
to_input.send_keys("LON")  # London
time.sleep(2)
to_input.send_keys(Keys.ARROW_DOWN)
time.sleep(1)
to_input.send_keys(Keys.ENTER)
print("✅ 'To' field filled")

# --- Select Departure Date (5 days from today) ---
depart_input = wait.until(EC.element_to_be_clickable((By.ID, "departDate1")))
depart_input.click()
time.sleep(1)
departure_date = datetime.now() + timedelta(days=5)
departure_str = departure_date.strftime("%Y-%m-%d")
depart_date_element = wait.until(EC.element_to_be_clickable(
    (By.XPATH, f"//li[@date-data='{departure_str}']")
))
depart_date_element.click()
print(f"✅ Departure date selected: {departure_str}")

# --- Select Return Date (Departure +7 days) ---
return_input = wait.until(EC.element_to_be_clickable((By.ID, "returnDate1")))
return_input.click()
time.sleep(1)
return_date = departure_date + timedelta(days=7)
return_str = return_date.strftime("%Y-%m-%d")
return_date_element = wait.until(EC.element_to_be_clickable(
    (By.XPATH, f"//li[@date-data='{return_str}']")
))
return_date_element.click()
print(f"✅ Return date selected: {return_str}")

# --- Cabin Class Dropdown (Business) ---
cabin_input = wait.until(EC.element_to_be_clickable((By.NAME, "cabinClass")))
driver.execute_script("arguments[0].scrollIntoView(true);", cabin_input)
driver.execute_script("arguments[0].click();", cabin_input)
time.sleep(1)

business_option = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[@class='suggestions']//span[text()='Business']")
))
driver.execute_script("arguments[0].click();", business_option)
print("✅ Cabin Class selected: Business")




# --- Click 'Search' button ---
search_btn = wait.until(EC.element_to_be_clickable((By.ID, "submitbtn")))
driver.execute_script("arguments[0].click();", search_btn)
print("✅ Search button clicked, waiting for new page")

# --- Wait for results container (instead of URL) ---
try:
    results_container = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "div.sort-filter-conatiner")
    ))
    print("✅ Search results container loaded")
except:
    print("⚠️ Search results container not found")

# --- Click 'Sort by Price' to show lowest fare first ---
try:
    sort_price_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "a.sort-price")
    ))
    driver.execute_script("arguments[0].click();", sort_price_btn)
    print("✅ 'Sort by Price' clicked, flights sorted by lowest price")
    time.sleep(3)  # wait for sorting
except Exception as e:
    print(f"⚠️ Could not click 'Sort by Price': {e}")


    # --- Click lowest price Business class flight ---
try:
    business_flight_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.cabin-class-business")
    ))
    driver.execute_script("arguments[0].click();", business_flight_btn)
    print("✅ Lowest price Business flight selected")
    time.sleep(3)  # wait for selection animation / page update
except Exception as e:
    print(f"⚠️ Could not click Business flight: {e}")


# --- Click 'Select' button for chosen flight ---
try:
    select_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "a.btn-price")
    ))
    driver.execute_script("arguments[0].click();", select_btn)
    print("✅ 'Select' button clicked")
    time.sleep(3)  # wait for next page or confirmation
except Exception as e:
    print(f"⚠️ Could not click 'Select' button: {e}")



# --- Optional: Wait a bit to see results ---
time.sleep(5)

# --- Close browser ---
driver.quit()
