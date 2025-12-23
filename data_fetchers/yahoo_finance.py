"""Fetch financial data from Yahoo Finance."""
import yfinance as yf
import pandas as pd
from typing import Dict, Any, Optional
from datetime import datetime, timedelta


class YahooFinanceFetcher:
    """Fetches financial data from Yahoo Finance."""

    def __init__(self, ticker: str):
        """Initialize with ticker symbol."""
        self.ticker = ticker.upper()
        self.stock = yf.Ticker(self.ticker)

    def get_historical_data(self, years: int = 10) -> Optional[pd.DataFrame]:
        """Get historical price data."""
        try:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=years*365)
            hist = self.stock.history(start=start_date, end=end_date)
            return hist
        except Exception as e:
            print(f"Error fetching historical data: {e}")
            return None

    def get_financials(self) -> Dict[str, Any]:
        """Get financial statements and key metrics."""
        try:
            data = {
                'income_statement': self.stock.financials,
                'balance_sheet': self.stock.balance_sheet,
                'cash_flow': self.stock.cashflow,
                'info': self.stock.info
            }
            return data
        except Exception as e:
            print(f"Error fetching financials: {e}")
            return {}

    def get_key_metrics(self) -> Dict[str, Any]:
        """Extract key metrics for LEAPS analysis."""
        try:
            info = self.stock.info

            metrics = {
                'company_name': info.get('longName', 'N/A'),
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'market_cap': info.get('marketCap', 0),
                'pe_ratio': info.get('trailingPE', 0),
                'forward_pe': info.get('forwardPE', 0),
                'peg_ratio': info.get('pegRatio', 0),
                'price_to_book': info.get('priceToBook', 0),
                'debt_to_equity': info.get('debtToEquity', 0),
                'current_ratio': info.get('currentRatio', 0),
                'roe': info.get('returnOnEquity', 0),
                'roa': info.get('returnOnAssets', 0),
                'profit_margin': info.get('profitMargins', 0),
                'operating_margin': info.get('operatingMargins', 0),
                'revenue_growth': info.get('revenueGrowth', 0),
                'earnings_growth': info.get('earningsGrowth', 0),
                'dividend_yield': info.get('dividendYield', 0),
                'beta': info.get('beta', 0),
                '52_week_high': info.get('fiftyTwoWeekHigh', 0),
                '52_week_low': info.get('fiftyTwoWeekLow', 0),
                'current_price': info.get('currentPrice', 0),
                'target_price': info.get('targetMeanPrice', 0),
                'recommendation': info.get('recommendationKey', 'N/A'),
            }

            return metrics
        except Exception as e:
            print(f"Error extracting key metrics: {e}")
            return {}

    def get_earnings_history(self) -> Optional[pd.DataFrame]:
        """Get historical earnings data."""
        try:
            earnings = self.stock.earnings
            return earnings
        except Exception as e:
            print(f"Error fetching earnings: {e}")
            return None
