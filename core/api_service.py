"""
API Service for fetching exchange rates.
Handles all external API communications.
"""

import requests
from datetime import datetime
from typing import Dict, Tuple, Optional
from config.settings import Settings


class ExchangeRateAPI:
    """Service for fetching exchange rates from external API."""
    
    def __init__(self):
        self.base_currency = Settings.BASE_CURRENCY
        self.exchange_rates: Dict[str, float] = {}
        self.last_update: Optional[str] = None
    
    def fetch_rates(self) -> Tuple[bool, str]:
        """
        Fetch exchange rates from the API.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            url = Settings.API_URL.format(base=self.base_currency)
            response = requests.get(url, timeout=Settings.API_TIMEOUT)
            response.raise_for_status()
            
            data = response.json()
            self.exchange_rates = data["rates"]
            self.last_update = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            return True, Settings.MSG_UPDATED.format(time=self.last_update)
            
        except requests.exceptions.RequestException as e:
            error_msg = Settings.MSG_CONNECTION_ERROR.format(error=str(e))
            return False, error_msg
        except Exception as e:
            return False, f"An error occurred: {str(e)}"
    
    def get_rates(self) -> Dict[str, float]:
        """Get the current exchange rates."""
        return self.exchange_rates
    
    def get_last_update(self) -> Optional[str]:
        """Get the timestamp of the last update."""
        return self.last_update
    
    def has_rates(self) -> bool:
        """Check if rates have been loaded."""
        return bool(self.exchange_rates)

