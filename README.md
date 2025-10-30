# 💱 Currency Exchange Application

A modern, well-structured currency converter application built with Python and tkinter. Features real-time exchange rates for 24+ popular currencies with a beautiful dark-themed interface.

## 🎯 Features

- 🌍 **Real-time Exchange Rates** - Fetches live rates from exchangerate-api.com
- 💰 **24+ Currencies** - Support for major world currencies
- 🎨 **Modern UI** - Beautiful dark theme with intuitive design
- ⚡ **Instant Conversion** - Quick and accurate currency calculations
- 🔄 **Swap Currencies** - One-click button to swap source and target currencies
- 📊 **Rate Display** - Shows current exchange rate for selected currency pair
- 🏗️ **Clean Architecture** - Well-organized, maintainable code structure

## 📁 Project Structure

```
currency app/
├── config/                 # Configuration files
│   ├── __init__.py
│   ├── theme.py           # UI theme and styling constants
│   └── settings.py        # Application settings and constants
├── core/                   # Business logic
│   ├── __init__.py
│   ├── api_service.py     # API communication service
│   └── converter.py       # Currency conversion logic
├── ui/                     # User interface
│   ├── __init__.py
│   ├── components.py      # Reusable UI components
│   └── main_window.py     # Main application window
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🏛️ Architecture

### Design Principles

The application follows **Clean Code** and **SOLID** principles:

- **Separation of Concerns** - Business logic, UI, and configuration are separated
- **Single Responsibility** - Each module has one clear purpose
- **Dependency Injection** - Services are injected where needed
- **Reusability** - UI components are modular and reusable
- **Maintainability** - Easy to update, test, and extend

### Module Breakdown

#### `config/`
- **theme.py** - All color schemes, fonts, and styling constants
- **settings.py** - API URLs, currency lists, and application constants

#### `core/`
- **api_service.py** - Handles all API communications (fetching exchange rates)
- **converter.py** - Pure business logic for currency conversions and validations

#### `ui/`
- **components.py** - Factory for creating styled widgets and reusable components
- **main_window.py** - Main application window and event handlers

#### Root
- **main.py** - Application entry point

## 🚀 Installation

1. **Clone or download this repository**

2. **Install required dependencies:**
```bash
pip install -r requirements.txt
```

## 💻 Usage

Run the application:
```bash
python main.py
```

### How to Use:

1. Enter the amount you want to convert
2. Select the source currency (From)
3. Select the target currency (To)
4. Click "Convert" to see the result
5. Use the swap button (⇄) to quickly reverse the currencies
6. Click "🔄 Refresh Rates" to update exchange rates

## 🎨 Customization

### Changing Colors

Edit `config/theme.py` to customize the color scheme:

```python
class Theme:
    BACKGROUND = "#1a1a2e"           # Main background
    SECONDARY_BACKGROUND = "#16213e"  # Panel background
    ACCENT = "#0f3460"                # Input fields
    HIGHLIGHT = "#00d4ff"             # Accent color (cyan)
    TEXT_PRIMARY = "#ffffff"          # Primary text
    TEXT_SECONDARY = "#a0a0a0"        # Secondary text
```

### Adding Currencies

Edit `config/settings.py` to add or remove supported currencies:

```python
CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "AUD", "CAD", ...
]
```

### Changing API

Edit `config/settings.py` to use a different exchange rate API:

```python
API_URL = "https://your-api-endpoint/{base}"
```

## 📋 Requirements

- Python 3.7 or higher
- Internet connection (for fetching exchange rates)
- tkinter (usually comes pre-installed with Python)
- requests library

## 🔌 API

This application uses the free tier of [ExchangeRate-API](https://www.exchangerate-api.com/) for fetching real-time exchange rates. No API key required for basic usage.

## 🧪 Testing

The modular structure makes it easy to test individual components:

```python
# Test converter logic
from core.converter import CurrencyConverter

rates = {"EUR": 0.86, "GBP": 0.75}
converter = CurrencyConverter(rates)
result, rate = converter.convert(100, "USD", "EUR")
print(f"Result: {result}")  # 86.0
```

## 🎯 Future Enhancements

- [ ] Unit tests for core logic
- [ ] Historical exchange rate charts
- [ ] Favorite currency pairs
- [ ] Offline mode with cached rates
- [ ] Multiple conversion calculations at once
- [ ] Currency symbols and flags
- [ ] Conversion history
- [ ] Support for cryptocurrencies

## 📝 Code Quality

This project follows best practices:

- ✅ **Type hints** for better code documentation
- ✅ **Docstrings** for all classes and methods
- ✅ **Single Responsibility Principle**
- ✅ **Separation of Concerns**
- ✅ **DRY (Don't Repeat Yourself)**
- ✅ **Modular and extensible design**

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

### Development Guidelines

1. Follow the existing code structure
2. Add type hints to new functions
3. Write docstrings for public methods
4. Keep functions small and focused
5. Separate UI from business logic

## 📄 License

This project is open source and available for personal and educational use.

## 🐛 Troubleshooting

**Issue: "Failed to fetch exchange rates"**
- Check your internet connection
- The API might be temporarily unavailable, try refreshing after a few moments

**Issue: "Invalid Input" error**
- Make sure you enter a valid number (e.g., 100 or 100.50)
- Don't use commas or special characters in the amount field

**Issue: Import errors**
- Make sure you're running from the project root directory
- Verify all required packages are installed: `pip install -r requirements.txt`

## 📧 Support

For issues, questions, or suggestions, please create an issue in the repository.
