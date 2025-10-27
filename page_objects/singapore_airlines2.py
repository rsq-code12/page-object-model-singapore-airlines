from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from datetime import datetime, timedelta
import time
from selenium.webdriver.common.action_chains import ActionChains

# --- Chrome setup ---
chrome_options = Options()
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)

# --- Open Singapore Airlines page ---
driver.get("https://www.singaporeair.com/en_UK/in/home#/book/bookflight")
time.sleep(2)

# --- Select One-way trip (top radio button) ---
try:
    one_way_radio = wait.until(EC.element_to_be_clickable((By.ID, "tripType1")))
    driver.execute_script("arguments[0].click();", one_way_radio)
    time.sleep(1)
    print(" One-way trip selected (radio button)")
except:
    print("One-way radio button not found, continuing")

# --- Fill 'From' field ---
from_input = wait.until(EC.element_to_be_clickable((By.ID, "flightOrigin1")))
from_input.click()
from_input.clear()
from_input.send_keys("SIN")  # Singapore
time.sleep(0.5)
from_input.send_keys(Keys.ARROW_DOWN)
from_input.send_keys(Keys.ENTER)
time.sleep(0.5)
print("'From' field filled")

# --- Fill 'To' field ---
to_input = wait.until(EC.element_to_be_clickable((By.ID, "bookFlightDestination")))
to_input.click()
to_input.clear()
to_input.send_keys("LON")  # London
time.sleep(0.5)
to_input.send_keys(Keys.ARROW_DOWN)
to_input.send_keys(Keys.ENTER)
time.sleep(0.5)
print("'To' field filled")

# --- Open Departure Calendar ---
depart_input = wait.until(EC.element_to_be_clickable((By.ID, "departDate1")))
depart_input.click()
time.sleep(1)

# --- Tick One-way checkbox inside calendar using label ---
try:
    one_way_label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='oneway_id']")))
    driver.execute_script("arguments[0].click();", one_way_label)
    time.sleep(0.5)
    print("One-way checkbox ticked via label")
except:
    print("One-way checkbox label not found, continuing")


# --- Select Departure Date (5 days from today) ---
departure_date = datetime.now() + timedelta(days=10)
departure_str = departure_date.strftime("%Y-%m-%d")
depart_date_element = wait.until(EC.element_to_be_clickable(
    (By.XPATH, f"//li[@date-data='{departure_str}']"))
)
depart_date_element.click()
time.sleep(0.5)
print(f"Departure date selected: {departure_str}")

# --- Done ---
print("From, To, One-way and Departure Date selection completed!")



# --- Cabin Class Dropdown (Business) ---
cabin_input = wait.until(EC.element_to_be_clickable((By.NAME, "cabinClass")))
driver.execute_script("arguments[0].scrollIntoView(true);", cabin_input)
driver.execute_script("arguments[0].click();", cabin_input)
time.sleep(2)
business_option = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[@class='suggestions']//span[text()='Business']")
))
driver.execute_script("arguments[0].click();", business_option)
time.sleep(2)
print("Cabin Class selected: Business")





try:
    # --- Locate and open the passengers input field ---
    passengers_input = wait.until(EC.presence_of_element_located((By.ID, "flightPassengers1")))
    driver.execute_script("arguments[0].scrollIntoView(true);", passengers_input)
    time.sleep(0.5)

    # Focus and click (to trigger dropdown)
    driver.execute_script("arguments[0].focus();", passengers_input)
    time.sleep(0.3)
    ActionChains(driver).move_to_element(passengers_input).click().perform()
    time.sleep(1.5)
    print("Passengers dropdown opened")

    # --- Locate the Adult + button (✅ fixed selector) ---
    add_adult_btn = wait.until(EC.element_to_be_clickable((
        By.CSS_SELECTOR, "button.btn--image_icon.input__number--ticker-plus"
    )))

    # --- Click once to make adults = 2 ---
    driver.execute_script("arguments[0].click();", add_adult_btn)
    time.sleep(1)
    print("Adult count increased by 1")

    # --- Verify updated count (✅ fixed selector) ---
    adult_count = wait.until(EC.presence_of_element_located((
        By.CSS_SELECTOR, "div.input__number--ticker-number"
    ))).text
    print(f"Adults selected: {adult_count}")

except Exception as e:
    print("Error while increasing adult count:", e)

# --- Click 'Search' button ---
search_btn = wait.until(EC.element_to_be_clickable((By.ID, "submitbtn")))
driver.execute_script("arguments[0].click();", search_btn)

time.sleep(20)  # Wait for results page
print("Search button clicked, waiting for results page")

# --- Step 1: Click on 'Price' to sort ---
price_sort = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.sort-price")))
driver.execute_script("arguments[0].click();", price_sort)
time.sleep(3)  # Wait for sorting to apply

print("Sorted by Price")

# --- Step 2: Grab all flight prices ---
prices_elements = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.flight-price")))

print("Flight Prices:")
for idx, price_elem in enumerate(prices_elements, start=1):
    try:
        from_currency = price_elem.find_element(By.CSS_SELECTOR, "span.from").text
        price_main = price_elem.find_element(By.CSS_SELECTOR, "span.price").text.split('.')[0]
        price_cents = price_elem.find_element(By.CSS_SELECTOR, "span.price-cent").text
        per_adult = price_elem.find_element(By.CSS_SELECTOR, "span.adult").text

        # Format: Flight 1: From SGD 8165.20 Per adult
        print(f"Flight {idx}: {from_currency} {price_main}.{price_cents} {per_adult}")

    except Exception as e:
        print(f"Error reading flight {idx} price:", e)



try:
    # Step 1: Click first Business class flight button
    business_flight_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "button.cabin-class-business")
    ))
    driver.execute_script("arguments[0].click();", business_flight_btn)
    time.sleep(2)
    print("Business class flight clicked")

    # Step 2: Click 'Select' button inside the expanded flight row
    select_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "a.btn-price span.ie-copy")
    ))
    driver.execute_script("arguments[0].click();", select_btn)
    time.sleep(2)
    print("'Select' button clicked, flight selected")

except Exception as e:
    print("Error selecting flight:", e)


try:
    # --- Locate 'Proceed' button inside fare button group ---
    proceed_btn = wait.until(EC.presence_of_element_located(
        (By.CSS_SELECTOR, "div.select-flight__fare-button-group button.btn.btn-primary")
    ))

    # --- Scroll button into center of view ---
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", proceed_btn)
    time.sleep(0.5)

    # --- Click using JavaScript to bypass overlays ---
    driver.execute_script("arguments[0].click();", proceed_btn)
    print("'Proceed' button clicked successfully")

except Exception as e:
    print("Error clicking 'Proceed' button:", e)


try:
    # --- Step 1: Open Title dropdown ---
    title_dropdown = wait.until(EC.element_to_be_clickable((By.ID, "personTitle")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", title_dropdown)
    driver.execute_script("arguments[0].click();", title_dropdown)
    time.sleep(0.5)

    # --- Step 2: Select first option (Mr) ---
    first_option = wait.until(EC.element_to_be_clickable((
        By.CSS_SELECTOR, "div.vue-simple-suggest.pax-dropdown li:first-child"
    )))
    driver.execute_script("arguments[0].click();", first_option)
    print("Passenger Title selected: Mr")

except Exception as e:
    print("Error selecting passenger title:", e)

try:
    # --- Step 1: Select Title (Mr) ---
    title_input = wait.until(EC.element_to_be_clickable((By.ID, "personTitle")))
    driver.execute_script("arguments[0].click();", title_input)
    time.sleep(1)
    
    mr_option = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='suggest-item']/div/span[text()='Mr']")))
    driver.execute_script("arguments[0].click();", mr_option)
    print("Title 'Mr' selected")
    time.sleep(1)

    # --- Step 2: Fill First Name ---
    first_name_input = wait.until(EC.element_to_be_clickable((By.ID, "firstName")))
    first_name_input.clear()
    first_name_input.send_keys("Akash")
    print("First name filled")
    time.sleep(0.5)

    # --- Step 3: Fill Last Name ---
    last_name_input = wait.until(EC.element_to_be_clickable((By.ID, "lastName")))
    last_name_input.clear()
    last_name_input.send_keys("Kumar")
    print("Last name filled")
    time.sleep(0.5)



    # --- Step 4: Fill Email ---
    email_input = wait.until(EC.element_to_be_clickable((By.ID, "passengerEmailAddress")))
    email_input.clear()
    email_input.send_keys("akashkumar.webdev@gmail.com")
    print("Email filled")
    time.sleep(0.5)

    # --- Step 5: Fill Mobile Number ---
    mobile_input = wait.until(EC.element_to_be_clickable((By.ID, "mobile-number")))
    mobile_input.clear()
    mobile_input.send_keys("8252472186")
    print("Mobile number filled")
    time.sleep(0.5)

    # --- Step 6: Click 'NEXT PASSENGER' ---
    next_passenger_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input.btn.btn-primary[value='NEXT PASSENGER']")))
    driver.execute_script("arguments[0].click();", next_passenger_btn)
    print("'NEXT PASSENGER' button clicked")
    time.sleep(2)

except Exception as e:
    print("Error filling passenger details:", e)


try:
    # --- Passenger 2 container ---
    passenger2_container = wait.until(EC.presence_of_element_located(
        (By.XPATH, "(//div[contains(@class,'accordion-item')])[2]")  # second accordion
    ))
    driver.execute_script("arguments[0].scrollIntoView(true);", passenger2_container)
    driver.execute_script("arguments[0].click();", passenger2_container)
    time.sleep(0.5)

    # --- Title (Mr) ---
    title_input = passenger2_container.find_element(By.XPATH, ".//input[@id='personTitle']")
    driver.execute_script("arguments[0].click();", title_input)
    time.sleep(0.5)
    mr_option = passenger2_container.find_element(By.XPATH, ".//div[@class='suggest-item']//span[text()='Mr']")
    driver.execute_script("arguments[0].click();", mr_option)
    print("Passenger 2 Title 'Mr' selected")

    # --- First Name ---
    first_name_input = passenger2_container.find_element(By.XPATH, ".//input[@id='firstName']")
    first_name_input.clear()
    first_name_input.send_keys("Rahul")
    print("Passenger 2 First name entered")

    # --- Last Name ---
    last_name_input = passenger2_container.find_element(By.XPATH, ".//input[@id='lastName']")
    last_name_input.clear()
    last_name_input.send_keys("Sharma")
    print("Passenger 2 Last name entered")

    # --- Tick 'Use same contact as Passenger 1' checkbox ---
    same_contact_label = passenger2_container.find_element(By.XPATH, ".//label[@for='use-same-contact']")
    driver.execute_script("arguments[0].click();", same_contact_label)
    print("'Use same contact as Passenger 1' checkbox ticked for Passenger 2")

except Exception as e:
    print("Error filling Passenger 2 details:", e)

try:
    # --- Wait for the NEXT button to be clickable ---
    next_button = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "input.btn.btn-primary.next")
    ))

    # --- Scroll into view and click ---
    driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
    next_button.click()
    print("NEXT button clicked successfully")

except Exception as e:
    print("Error clicking NEXT button:", e)


try:
    # --- Wait for passenger confirmation lightbox ---
    confirm_box = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "div.bsp__lightbox-passenger-confirm-container")
    ))

    # --- Find all passenger detail wrappers ---
    passenger_wraps = confirm_box.find_elements(By.CSS_SELECTOR, "div.bsp-lightbox-passenger-details-wrap")

    for i, wrap in enumerate(passenger_wraps, start=1):
        name = wrap.find_element(By.CSS_SELECTOR, ".passenger-name strong").text
        email = wrap.find_element(By.CSS_SELECTOR, ".email-address strong").text
        print(f"Passenger {i}: {name} | Email: {email}")

    # --- Click Next button ---
    next_btn = confirm_box.find_element(By.CSS_SELECTOR, "button.btn-primary-next")
    driver.execute_script("arguments[0].click();", next_btn)
    time.sleep(1)  # wait before clicking
    print("Next button clicked successfully")

except Exception as e:
    print("Error reading passenger details or clicking NEXT:", e)

try:
    # --- Wait for Seat selection Next button ---
    seat_next_btn = wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, "div.seatmap_submit input.btn-primary")
    ))
    time.sleep(1)  # wait before clicking
    driver.execute_script("arguments[0].click();", seat_next_btn)
    print("Seat selection 'Next: Add-Ons' button clicked successfully")

except Exception as e:
    print("Error clicking Seat Next button:", e)   


try:
    # --- Select 'No' for Insurance ---
    insurance_no_radio = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//input[@name='insuranceOption' and @value='no']")
    ))
    time.sleep(1)  # wait before clicking
    driver.execute_script("arguments[0].click();", insurance_no_radio)
    print("'No' selected for insurance")

    # --- Click Next button for Add-Ons ---
    addons_next_btn = wait.until(EC.element_to_be_clickable(
        (By.ID, "forced_insurance_bottom_next_button")
    ))
    time.sleep(1)  # wait before clicking
    driver.execute_script("arguments[0].click();", addons_next_btn)
    print("Add-Ons page 'Next' button clicked successfully")

except Exception as e:
    print("Error selecting insurance or clicking Next:", e)

# --- Wait 30 seconds before closing browser ---
time.sleep(30)
driver.quit()

