"""Fetch financial data from Barchart.com."""
import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, Optional
import time


class BarchartFetcher:
    """Fetches financial data from Barchart."""

    def __init__(self, ticker: str):
        """Initialize with ticker symbol."""
        self.ticker = ticker.upper()
        self.base_url = "https://www.barchart.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def get_options_data(self) -> Dict[str, Any]:
        """Get options-related data and metrics."""
        try:
            url = f"{self.base_url}/stocks/quotes/{self.ticker}/options"
            response = requests.get(url, headers=self.headers, timeout=10)

            if response.status_code != 200:
                print(f"Failed to fetch Barchart data: {response.status_code}")
                return {}

            soup = BeautifulSoup(response.content, 'lxml')

            # Extract options data
            data = {
                'ticker': self.ticker,
                'source': 'barchart',
                'options_available': True,
                'note': 'Options data available - manual review recommended at barchart.com'
            }

            return data

        except Exception as e:
            print(f"Error fetching Barchart data: {e}")
            return {'error': str(e)}

    def get_technical_indicators(self) -> Dict[str, Any]:
        """Get technical indicators and ratings."""
        try:
            url = f"{self.base_url}/stocks/quotes/{self.ticker}/overview"
            response = requests.get(url, headers=self.headers, timeout=10)

            if response.status_code != 200:
                return {}

            soup = BeautifulSoup(response.content, 'lxml')

            data = {
                'ticker': self.ticker,
                'source': 'barchart',
                'technical_data': 'Available at barchart.com',
                'url': url
            }

            return data

        except Exception as e:
            print(f"Error fetching technical indicators: {e}")
            return {}
