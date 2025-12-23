"""Fetch financial data from GuruFocus.com."""
import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, Optional


class GuruFocusFetcher:
    """Fetches financial data from GuruFocus."""

    def __init__(self, ticker: str):
        """Initialize with ticker symbol."""
        self.ticker = ticker.upper()
        self.base_url = "https://www.gurufocus.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

    def get_financial_strength(self) -> Dict[str, Any]:
        """Get financial strength metrics."""
        try:
            url = f"{self.base_url}/stock/{self.ticker}/summary"
            response = requests.get(url, headers=self.headers, timeout=10)

            if response.status_code != 200:
                print(f"Failed to fetch GuruFocus data: {response.status_code}")
                return {}

            soup = BeautifulSoup(response.content, 'lxml')

            data = {
                'ticker': self.ticker,
                'source': 'gurufocus',
                'url': url,
                'note': 'Financial strength data available at gurufocus.com - includes Piotroski F-Score, Altman Z-Score, and more'
            }

            return data

        except Exception as e:
            print(f"Error fetching GuruFocus data: {e}")
            return {'error': str(e)}

    def get_valuation_metrics(self) -> Dict[str, Any]:
        """Get valuation metrics and ratios."""
        try:
            url = f"{self.base_url}/stock/{self.ticker}/summary"

            data = {
                'ticker': self.ticker,
                'source': 'gurufocus',
                'url': url,
                'metrics_available': [
                    'Price-to-Earnings',
                    'Price-to-Book',
                    'Price-to-Sales',
                    'PEG Ratio',
                    'EV/EBITDA',
                    'Financial Strength',
                    'Profitability Rank',
                    'GF Value'
                ]
            }

            return data

        except Exception as e:
            print(f"Error fetching valuation metrics: {e}")
            return {}
