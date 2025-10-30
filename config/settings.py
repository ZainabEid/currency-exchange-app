"""
Application settings and constants.
"""

class Settings:
    """Application configuration settings."""
    
    # API Configuration
    API_URL = "https://api.exchangerate-api.com/v4/latest/{base}"
    API_TIMEOUT = 10
    BASE_CURRENCY = "USD"
    
    # Supported Currencies
    CURRENCIES = [
        "USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY",
        "INR", "MXN", "BRL", "ZAR", "NZD", "SGD", "HKD", "SEK",
        "NOK", "KRW", "TRY", "RUB", "PLN", "THB", "IDR", "MYR"
    ]
    
    # Default Values
    DEFAULT_FROM_CURRENCY = "USD"
    DEFAULT_TO_CURRENCY = "EUR"
    DEFAULT_AMOUNT = "1.00"
    
    # UI Messages
    MSG_LOADING = "Loading exchange rates..."
    MSG_UPDATED = "✓ Rates updated: {time}"
    MSG_FAILED = "❌ Failed to fetch rates"
    MSG_ERROR = "❌ Error loading rates"
    MSG_NO_DATA = "Exchange rates not available. Please refresh."
    MSG_INVALID_INPUT = "Please enter a valid number for the amount."
    MSG_CURRENCY_ERROR = "Selected currency not found in exchange rates."
    MSG_CONNECTION_ERROR = "Failed to fetch exchange rates:\n{error}\n\nPlease check your internet connection."
    MSG_RESULT_PLACEHOLDER = "Click Convert to see result"
    MSG_RATE_PLACEHOLDER = "Exchange rate will appear here"

