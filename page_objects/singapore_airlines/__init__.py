"""
Singapore Airlines Page Objects Package
This package contains page objects for the Singapore Airlines website.
"""

from page_objects.singapore_airlines.home_page import HomePage
from page_objects.singapore_airlines.flight_results_page import FlightResultsPage
from page_objects.singapore_airlines.passenger_details_page import PassengerDetailsPage
from page_objects.singapore_airlines.seat_selection_page import SeatSelectionPage
from page_objects.singapore_airlines.payment_page import PaymentPage

__all__ = [
    'HomePage',
    'FlightResultsPage',
    'PassengerDetailsPage',
    'SeatSelectionPage',
    'PaymentPage'
]