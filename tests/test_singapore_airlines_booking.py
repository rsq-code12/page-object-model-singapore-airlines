"""
Test script for Singapore Airlines booking flow
This script tests the booking flow for Singapore Airlines using the page object model.
"""

import sys
import os
import time
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from tabulate import tabulate  #  for pretty table formatting

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import page objects
from page_objects.singapore_airlines.home_page import HomePage


def setup_logging():
    """Set up logging configuration"""
    log_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'log')
    os.makedirs(log_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    log_file = os.path.join(log_dir, f'singapore_airlines_test_{timestamp}.log')
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)


def setup_driver():
    """Set up the WebDriver"""
    chrome_options = Options()
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(options=chrome_options)
    return driver


def test_singapore_airlines_booking():
    """Test the Singapore Airlines booking flow"""
    logger = setup_logging()
    logger.info(" Starting Singapore Airlines booking test...")
    
    try:
        driver = setup_driver()
        logger.info(" WebDriver initialized")

        # Load Home Page
        home_page = HomePage(driver).load()
        logger.info(" Home page loaded")

        # Select one-way trip
        home_page.select_one_way_trip()

        # Select destinations
        home_page.set_from_destination("SINGA")
        home_page.set_to_destination("LON")

        # Set departure date (10 days from now)
        home_page.set_departure_date(days_from_now=10)

        # Select cabin class
        home_page.select_cabin_class("Business")

        # Set 2 adult passengers
        home_page.set_passengers(adults=2)

        # Search for flights
        flight_results_page = home_page.search_flights()
        logger.info("🔎 Flight search completed, on results page")

        # Sort and get flight prices
        flight_results_page.sort_by_price()
        flight_prices = flight_results_page.get_flight_prices()

        #  Clean and display proper table
        cleaned_prices = []
        for p in flight_prices:
            if p.get("price_main") and p.get("currency"):
                cleaned_prices.append(p)

        # ---  FLIGHT PRICES TABLE ---
        headers = ["#", "Currency", "Amount", "Per Adult"]
        table_data = []
        for idx, price in enumerate(cleaned_prices, start=1):
            currency = price.get("currency", "N/A")
            amount = f"{price.get('price_main', '0')}.{price.get('price_cents', '00')}"
            per_adult = price.get("per_adult", "PER ADULT")
            table_data.append([idx, currency, amount, per_adult])

        print("\n" + "=" * 60)
        print("  FLIGHT PRICES TABLE")
        print("=" * 60)
        print(tabulate(table_data, headers=headers, tablefmt="grid"))

        # Select first business class flight
        flight_results_page.select_business_class_flight(flight_index=1)

        # Proceed to passenger details
        passenger_details_page = flight_results_page.proceed_to_passenger_details()
        logger.info(" Proceeding to passenger details")

        # ---  PASSENGER DETAILS TABLE ---
        passengers = [
            {
                "No": 1,
                "Title": "Mr",
                "First Name": "Akash",
                "Last Name": "Kumar",
                "Email": "akashkumar.webdev@gmail.com",
                "Mobile": "8252472186"
            },
            {
                "No": 2,
                "Title": "Mr",
                "First Name": "Rahul",
                "Last Name": "Sharma",
                "Email": "rahul.sharma@gmail.com",
                "Mobile": "9876543210"
            }
        ]

        # Fill passengers
        for p in passengers:
            passenger_details_page.fill_passenger_details(
                passenger_num=p["No"],
                title=p["Title"],
                first_name=p["First Name"],
                last_name=p["Last Name"],
                email=p["Email"],
                mobile=p["Mobile"]
            )

        #  Display Passenger Table
        print("\n" + "=" * 80)
        print("  PASSENGER DETAILS TABLE")
        print("=" * 80)
        print(tabulate(
            [[p["No"], p["Title"], p["First Name"], p["Last Name"], p["Email"], p["Mobile"]] for p in passengers],
            headers=["No", "Title", "First Name", "Last Name", "Email", "Mobile"],
            tablefmt="grid",
            stralign="center"
        ))
        print("=" * 80 + "\n")

        # Proceed to seat selection
        seat_selection_page = passenger_details_page.proceed_to_seat_selection()
        logger.info(" Proceeding to seat selection")

        # Skip seat selection
        seat_selection_page.skip_seat_selection()

        # Decline insurance and go to payment
        payment_page = seat_selection_page.decline_insurance()
        logger.info(" Proceeding to payment page")

        # Verify payment page
        if payment_page.verify_payment_page_loaded():
            booking_summary = payment_page.get_booking_summary()
            logger.info(f" Booking summary: {booking_summary}")
            logger.info(" Test completed successfully!")
        else:
            logger.error(" Failed to reach payment page")

        time.sleep(3)

    except Exception as e:
        logger.error(f" Test failed with error: {e}")
        raise
    finally:
        try:
            driver = setup_driver()
            driver.quit()
            logger.info(" Browser closed")
        except Exception:
            logger.warning(" Driver already closed or not initialized")


if __name__ == "__main__":
    test_singapore_airlines_booking()
