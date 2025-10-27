"""
Browser Configuration module
This module contains configuration settings for browsers.
"""

# Browser types
BROWSER_TYPES = {
    'chrome': 'Chrome',
    'firefox': 'Firefox',
    'edge': 'Edge'
}

# Default browser settings
DEFAULT_BROWSER = 'chrome'
DEFAULT_HEADLESS = False
DEFAULT_WINDOW_SIZE = (1920, 1080)

# Browser-specific settings
CHROME_OPTIONS = [
    '--disable-gpu',
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-extensions'
]

FIREFOX_OPTIONS = [
    '--disable-gpu',
    '--no-sandbox'
]

EDGE_OPTIONS = [
    '--disable-gpu',
    '--no-sandbox'
]

# Remote WebDriver settings
REMOTE_EXECUTION = False
REMOTE_URL = 'http://localhost:4444/wd/hub'

# Browser capabilities
CAPABILITIES = {
    'chrome': {
        'browserName': 'chrome',
        'platform': 'ANY',
        'version': ''
    },
    'firefox': {
        'browserName': 'firefox',
        'platform': 'ANY',
        'version': ''
    },
    'edge': {
        'browserName': 'MicrosoftEdge',
        'platform': 'ANY',
        'version': ''
    }
}