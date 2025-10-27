# Singapore Airlines Automation Framework

This is a Page Object Model (POM) based test automation framework for Singapore Airlines website, inspired by the [qxf2-page-object-model](https://github.com/qxf2/qxf2-page-object-model) framework.

## Directory Structure

```
./
|_ conf/                  # Configuration files
|_ core_helpers/          # Core helper modules
|_ endpoints/             # API endpoints (for API testing)
|_ log/                   # Log files
|_ page_objects/          # Page object classes
   |_ singapore_airlines/ # Singapore Airlines page objects
|_ screenshots/           # Screenshots
|_ tests/                 # Test scripts
|_ utils/                 # Utility modules
```

## Page Objects

The framework follows the Page Object Model design pattern, which provides the following benefits:

1. **Separation of concerns**: Test logic is separated from page implementation details
2. **Reusability**: Page objects can be reused across multiple test cases
3. **Maintainability**: Changes to the UI only require updates in one place
4. **Readability**: Tests are more readable and focused on business logic

### Singapore Airlines Page Objects

- `HomePage`: Represents the Singapore Airlines home page with booking form
- `FlightResultsPage`: Represents the flight search results page
- `PassengerDetailsPage`: Represents the passenger details page
- `SeatSelectionPage`: Represents the seat selection page
- `PaymentPage`: Represents the payment page

## Utilities

- `Logger`: Utility for setting up and managing logging
- `DriverFactory`: Factory for creating WebDriver instances
- `ScreenshotUtil`: Utility for capturing screenshots

## Configuration

- `browser_config.py`: Browser configuration settings
- `test_config.py`: Test configuration settings and test data

## Running Tests

To run the Singapore Airlines booking test:

```bash
python tests/test_singapore_airlines_booking.py
```

## Requirements

- Python 3.6+
- Selenium WebDriver
- Chrome/Firefox/Edge browser

## Features

- Page Object Model design pattern
- Robust error handling
- Detailed logging
- Screenshot capture
- Configuration management
- Cross-browser support