"""
Currency conversion logic.
Contains all business logic for currency calculations.
"""

from typing import Dict, Tuple, Optional
from config.settings import Settings


class CurrencyConverter:
    """Handles currency conversion calculations."""
    
    def __init__(self, exchange_rates: Dict[str, float]):
        self.exchange_rates = exchange_rates
        self.base_currency = Settings.BASE_CURRENCY
    
    def convert(
        self, 
        amount: float, 
        from_currency: str, 
        to_currency: str
    ) -> Tuple[float, float]:
        """
        Convert amount from one currency to another.
        
        Args:
            amount: The amount to convert
            from_currency: Source currency code
            to_currency: Target currency code
            
        Returns:
            Tuple of (converted_amount, exchange_rate)
            
        Raises:
            KeyError: If currency not found in exchange rates
        """
        if from_currency == self.base_currency:
            rate = self.exchange_rates[to_currency]
            result = amount * rate
        elif to_currency == self.base_currency:
            rate = 1 / self.exchange_rates[from_currency]
            result = amount * rate
        else:
            # Convert through base currency (USD)
            to_base = amount / self.exchange_rates[from_currency]
            result = to_base * self.exchange_rates[to_currency]
            rate = self.exchange_rates[to_currency] / self.exchange_rates[from_currency]
        
        return result, rate
    
    def format_result(
        self, 
        amount: float, 
        currency: str
    ) -> str:
        """
        Format the conversion result for display.
        
        Args:
            amount: The amount to format
            currency: Currency code
            
        Returns:
            Formatted string (e.g., "1,234.56 EUR")
        """
        return f"{amount:,.2f} {currency}"
    
    def format_rate(
        self, 
        rate: float, 
        from_currency: str, 
        to_currency: str
    ) -> str:
        """
        Format the exchange rate for display.
        
        Args:
            rate: Exchange rate value
            from_currency: Source currency code
            to_currency: Target currency code
            
        Returns:
            Formatted string (e.g., "1 USD = 0.8600 EUR")
        """
        return f"1 {from_currency} = {rate:.4f} {to_currency}"
    
    def validate_amount(self, amount_str: str) -> Tuple[bool, Optional[float]]:
        """
        Validate and parse the amount input.
        
        Args:
            amount_str: String representation of amount
            
        Returns:
            Tuple of (is_valid: bool, parsed_amount: Optional[float])
        """
        try:
            amount = float(amount_str)
            return True, amount
        except ValueError:
            return False, None

