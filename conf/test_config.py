"""
Test Configuration module
This module contains configuration settings for tests.
"""

# Test execution settings
IMPLICIT_WAIT_TIME = 10  # seconds
EXPLICIT_WAIT_TIME = 20  # seconds
PAGE_LOAD_TIMEOUT = 30  # seconds
SCRIPT_TIMEOUT = 30  # seconds

# Screenshot settings
TAKE_SCREENSHOT_ON_FAILURE = True
SCREENSHOT_DIR = None  # None means use default directory

# Logging settings
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_DIR = None  # None means use default directory

# Test data
TEST_DATA = {
    'singapore_airlines': {
        'url': 'https://www.singaporeair.com/en_UK/in/home#/book/bookflight',
        'from_destination': 'SIN',  # Singapore
        'to_destination': 'LON',    # London
        'days_from_now': 10,        # Departure date (days from today)
        'cabin_class': 'Business',
        'adults': 2,
        'passengers': [
            {
                'title': 'Mr',
                'first_name': 'Akash',
                'last_name': 'Kumar',
                'email': 'akashkumar.webdev@gmail.com',
                'mobile': '8252472186'
            },
            {
                'title': 'Mr',
                'first_name': 'Rahul',
                'last_name': 'Sharma'
            }
        ]
    }
}

# Retry settings
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds