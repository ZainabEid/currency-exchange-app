# 🚀 Quick Start Guide

## Project Structure

```
currency app/
│
├── 📁 config/              # Configuration & Settings
│   ├── __init__.py
│   ├── theme.py           # Colors, fonts, styling
│   └── settings.py        # API URLs, currencies, messages
│
├── 📁 core/               # Business Logic
│   ├── __init__.py
│   ├── api_service.py    # Fetches exchange rates from API
│   └── converter.py      # Conversion calculations & validation
│
├── 📁 ui/                 # User Interface
│   ├── __init__.py
│   ├── components.py     # Reusable UI widgets
│   └── main_window.py    # Main application window
│
├── 📄 main.py             # Entry point - Run this!
├── 📄 requirements.txt    # Dependencies
├── 📄 README.md           # Full documentation
├── 📄 ARCHITECTURE.md     # Architecture details
└── 📄 .gitignore         # Git ignore patterns
```

## 🎯 Run the Application

```bash
python main.py
```

That's it! The organized structure is ready to go.

## 📝 Common Tasks

### Change Colors
Edit `config/theme.py`:
```python
HIGHLIGHT = "#00d4ff"  # Change to your color
```

### Add a Currency
Edit `config/settings.py`:
```python
CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "BTC", "NEW_CURRENCY"
]
```

### Change API
Edit `config/settings.py`:
```python
API_URL = "https://your-api-url/{base}"
```

### Modify UI Layout
Edit `ui/main_window.py` in the `_build_*()` methods

### Add Business Logic
Create new file in `core/` directory

## 🧪 Testing Individual Components

```python
# Test converter
from core.converter import CurrencyConverter

rates = {"EUR": 0.86, "GBP": 0.75}
converter = CurrencyConverter(rates)
result, rate = converter.convert(100, "USD", "EUR")
print(f"Result: {result}")  # 86.0

# Test API service
from core.api_service import ExchangeRateAPI

api = ExchangeRateAPI()
success, message = api.fetch_rates()
print(f"Success: {success}")
print(f"Rates: {len(api.get_rates())} currencies")
```

## 📦 File Descriptions

### Configuration Files
- **config/theme.py** - All colors, fonts, and visual styling
- **config/settings.py** - API endpoints, currencies, default values

### Core Logic
- **core/api_service.py** - API communication (fetch rates)
- **core/converter.py** - Pure conversion math (no UI)

### User Interface
- **ui/components.py** - Button/Label/Entry factories
- **ui/main_window.py** - Window layout & event handlers

### Entry Point
- **main.py** - Start here, imports MainWindow

## 🎨 Customization Examples

### Example 1: Add a New Currency

1. Open `config/settings.py`
2. Add to `CURRENCIES` list:
```python
CURRENCIES = [
    "USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY",
    "INR", "MXN", "BRL", "ZAR", "NZD", "SGD", "HKD", "SEK",
    "NOK", "KRW", "TRY", "RUB", "PLN", "THB", "IDR", "MYR",
    "AED"  # Added United Arab Emirates Dirham
]
```
3. Run `python main.py` - Done!

### Example 2: Change Theme to Blue

1. Open `config/theme.py`
2. Update colors:
```python
class Theme:
    BACKGROUND = "#0a192f"
    SECONDARY_BACKGROUND = "#112240"
    ACCENT = "#1d3557"
    HIGHLIGHT = "#64ffda"  # Teal accent
    TEXT_PRIMARY = "#e6f1ff"
    TEXT_SECONDARY = "#8892b0"
```
3. Run `python main.py` - New theme applied!

### Example 3: Change Default Currency

1. Open `config/settings.py`
2. Update defaults:
```python
DEFAULT_FROM_CURRENCY = "GBP"  # Changed from USD
DEFAULT_TO_CURRENCY = "USD"    # Changed from EUR
DEFAULT_AMOUNT = "100.00"      # Changed from 1.00
```
3. Run `python main.py` - New defaults!

## 🐛 Troubleshooting

### Import Errors
- Make sure you're in the project root directory
- Run: `cd "C:\projects\currency app"`

### API Errors
- Check internet connection
- API might be rate-limited (wait a few minutes)

### Module Not Found
- Verify all folders have `__init__.py` files
- Check `requirements.txt` is installed: `pip install -r requirements.txt`

## 📚 Learn More

- Read `ARCHITECTURE.md` for detailed architecture
- Read `README.md` for full documentation
- Check code comments in each file for details

## ✅ Benefits of This Structure

✅ **Easy to navigate** - Clear folder names
✅ **Easy to modify** - Know exactly where to make changes
✅ **Easy to test** - Pure functions in `core/`
✅ **Easy to extend** - Add new modules without breaking existing
✅ **Professional** - Follows industry best practices
✅ **Maintainable** - Future-proof architecture

---

**Happy coding! 🎉**

