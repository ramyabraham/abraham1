#!/usr/bin/env python3
"""
Stock Options Analysis Agent for LEAPS Assessment

This agent analyzes publicly traded companies for LEAPS options trading suitability
by reviewing 10 years of financial history and metrics from multiple sources.

Usage:
    python stock_options_agent.py <TICKER_SYMBOL>

Example:
    python stock_options_agent.py AAPL
"""

import sys
import argparse
from typing import Dict, Any
from datetime import datetime
from tabulate import tabulate

from data_fetchers.yahoo_finance import YahooFinanceFetcher
from data_fetchers.barchart import BarchartFetcher
from data_fetchers.gurufocus import GuruFocusFetcher
from analyzers.leaps_analyzer import LEAPSAnalyzer


class StockOptionsAgent:
    """Main agent for stock options analysis."""

    def __init__(self, ticker: str):
        """Initialize the agent with a ticker symbol."""
        self.ticker = ticker.upper()
        self.yahoo = YahooFinanceFetcher(ticker)
        self.barchart = BarchartFetcher(ticker)
        self.gurufocus = GuruFocusFetcher(ticker)
        self.analyzer = LEAPSAnalyzer()

    def run_analysis(self) -> Dict[str, Any]:
        """Run comprehensive LEAPS analysis."""
        print(f"\n{'='*80}")
        print(f"  STOCK OPTIONS ANALYSIS AGENT - LEAPS ASSESSMENT")
        print(f"{'='*80}")
        print(f"\nAnalyzing: {self.ticker}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"\n{'='*80}\n")

        # Fetch data from Yahoo Finance
        print("📊 Fetching data from Yahoo Finance...")
        metrics = self.yahoo.get_key_metrics()
        historical_data = self.yahoo.get_historical_data(years=10)
        earnings = self.yahoo.get_earnings_history()

        if not metrics:
            print("❌ Failed to fetch data from Yahoo Finance")
            return {}

        print(f"✓ Retrieved metrics for {metrics.get('company_name', self.ticker)}")
        print(f"  Sector: {metrics.get('sector', 'N/A')}")
        print(f"  Industry: {metrics.get('industry', 'N/A')}\n")

        # Fetch data from Barchart
        print("📊 Fetching options data from Barchart.com...")
        barchart_data = self.barchart.get_options_data()
        barchart_technical = self.barchart.get_technical_indicators()
        print("✓ Barchart data retrieved\n")

        # Fetch data from GuruFocus
        print("📊 Fetching financial strength data from GuruFocus.com...")
        gurufocus_strength = self.gurufocus.get_financial_strength()
        gurufocus_valuation = self.gurufocus.get_valuation_metrics()
        print("✓ GuruFocus data retrieved\n")

        # Run LEAPS analysis
        print("🔍 Performing LEAPS analysis...")
        print(f"{'='*80}\n")

        analysis = self.analyzer.analyze(metrics, historical_data)

        # Display results
        self._display_results(metrics, analysis, barchart_data, gurufocus_strength)

        return analysis

    def _display_results(self, metrics: Dict[str, Any], analysis: Dict[str, Any],
                        barchart_data: Dict[str, Any], gurufocus_data: Dict[str, Any]):
        """Display analysis results in a formatted way."""

        # Company Overview
        print("📈 COMPANY OVERVIEW")
        print("-" * 80)
        overview_data = [
            ["Company", metrics.get('company_name', 'N/A')],
            ["Ticker", self.ticker],
            ["Sector", metrics.get('sector', 'N/A')],
            ["Industry", metrics.get('industry', 'N/A')],
            ["Market Cap", f"${metrics.get('market_cap', 0):,.0f}"],
            ["Current Price", f"${metrics.get('current_price', 0):.2f}"],
            ["52-Week Range", f"${metrics.get('52_week_low', 0):.2f} - ${metrics.get('52_week_high', 0):.2f}"],
        ]
        print(tabulate(overview_data, tablefmt="simple"))
        print()

        # Key Financial Metrics
        print("💰 KEY FINANCIAL METRICS")
        print("-" * 80)
        financial_data = [
            ["P/E Ratio", f"{metrics.get('pe_ratio', 0):.2f}"],
            ["Forward P/E", f"{metrics.get('forward_pe', 0):.2f}"],
            ["PEG Ratio", f"{metrics.get('peg_ratio', 0):.2f}"],
            ["Price-to-Book", f"{metrics.get('price_to_book', 0):.2f}"],
            ["Debt-to-Equity", f"{metrics.get('debt_to_equity', 0):.2f}"],
            ["Current Ratio", f"{metrics.get('current_ratio', 0):.2f}"],
            ["Beta", f"{metrics.get('beta', 0):.2f}"],
        ]
        print(tabulate(financial_data, tablefmt="simple"))
        print()

        # Profitability Metrics
        print("📊 PROFITABILITY & RETURNS")
        print("-" * 80)
        profitability_data = [
            ["Profit Margin", f"{metrics.get('profit_margin', 0)*100:.2f}%"],
            ["Operating Margin", f"{metrics.get('operating_margin', 0)*100:.2f}%"],
            ["Return on Equity (ROE)", f"{metrics.get('roe', 0)*100:.2f}%"],
            ["Return on Assets (ROA)", f"{metrics.get('roa', 0)*100:.2f}%"],
        ]
        print(tabulate(profitability_data, tablefmt="simple"))
        print()

        # Growth Metrics
        print("🚀 GROWTH METRICS")
        print("-" * 80)
        growth_data = [
            ["Revenue Growth", f"{metrics.get('revenue_growth', 0)*100:.2f}%"],
            ["Earnings Growth", f"{metrics.get('earnings_growth', 0)*100:.2f}%"],
            ["Target Price", f"${metrics.get('target_price', 0):.2f}"],
            ["Analyst Recommendation", metrics.get('recommendation', 'N/A').upper()],
        ]
        print(tabulate(growth_data, tablefmt="simple"))
        print()

        # LEAPS Analysis Scores
        print("⭐ LEAPS SUITABILITY SCORES")
        print("-" * 80)
        scores = analysis.get('scores', {})
        score_data = [
            ["Financial Strength", f"{scores.get('financial_strength', 0):.1f}/100", self._get_rating(scores.get('financial_strength', 0))],
            ["Growth Potential", f"{scores.get('growth_potential', 0):.1f}/100", self._get_rating(scores.get('growth_potential', 0))],
            ["Valuation", f"{scores.get('valuation', 0):.1f}/100", self._get_rating(scores.get('valuation', 0))],
            ["Profitability", f"{scores.get('profitability', 0):.1f}/100", self._get_rating(scores.get('profitability', 0))],
            ["Momentum", f"{scores.get('momentum', 0):.1f}/100", self._get_rating(scores.get('momentum', 0))],
            ["", "", ""],
            ["OVERALL SCORE", f"{analysis.get('overall_score', 0):.1f}/100", self._get_rating(analysis.get('overall_score', 0))],
        ]
        print(tabulate(score_data, headers=["Category", "Score", "Rating"], tablefmt="simple"))
        print()

        # Recommendation
        print("🎯 RECOMMENDATION")
        print("-" * 80)
        recommendation = analysis.get('recommendation', '')
        print(f"\n  {recommendation}\n")
        print("-" * 80)
        print()

        # Strengths
        if analysis.get('strengths'):
            print("✅ KEY STRENGTHS")
            print("-" * 80)
            for strength in analysis['strengths']:
                print(f"  • {strength}")
            print()

        # Concerns
        if analysis.get('concerns'):
            print("⚠️  KEY CONCERNS")
            print("-" * 80)
            for concern in analysis['concerns']:
                print(f"  • {concern}")
            print()

        # Detailed Criteria Analysis
        print("📋 DETAILED LEAPS CRITERIA ANALYSIS")
        print("-" * 80)
        criteria = analysis.get('criteria_analysis', {})

        if 'financial_stability' in criteria:
            fs = criteria['financial_stability']
            print(f"\n Financial Stability: {fs.get('assessment', 'N/A')}")
            print(f"  - Debt-to-Equity: {fs.get('debt_to_equity', 'N/A')}")
            print(f"  - Current Ratio: {fs.get('current_ratio', 'N/A')}")

        if 'growth_trajectory' in criteria:
            gt = criteria['growth_trajectory']
            print(f"\n Growth Trajectory: {gt.get('assessment', 'N/A')}")
            print(f"  - Revenue Growth: {gt.get('revenue_growth', 'N/A')}")
            print(f"  - Earnings Growth: {gt.get('earnings_growth', 'N/A')}")

        if 'valuation' in criteria:
            val = criteria['valuation']
            print(f"\n Valuation: {val.get('assessment', 'N/A')}")
            print(f"  - P/E Ratio: {val.get('pe_ratio', 'N/A')}")
            print(f"  - PEG Ratio: {val.get('peg_ratio', 'N/A')}")
            print(f"  - Price-to-Book: {val.get('price_to_book', 'N/A')}")

        if 'profitability' in criteria:
            prof = criteria['profitability']
            print(f"\n Profitability: {prof.get('assessment', 'N/A')}")
            print(f"  - Profit Margin: {prof.get('profit_margin', 'N/A')}")
            print(f"  - ROE: {prof.get('roe', 'N/A')}")
            print(f"  - ROA: {prof.get('roa', 'N/A')}")

        print()

        # Additional Resources
        print("🔗 ADDITIONAL RESOURCES")
        print("-" * 80)
        resources = [
            ["Yahoo Finance", f"https://finance.yahoo.com/quote/{self.ticker}"],
            ["Barchart Options", f"https://www.barchart.com/stocks/quotes/{self.ticker}/options"],
            ["GuruFocus", f"https://www.gurufocus.com/stock/{self.ticker}/summary"],
            ["Barchart Technical", f"https://www.barchart.com/stocks/quotes/{self.ticker}/overview"],
        ]
        print(tabulate(resources, headers=["Source", "URL"], tablefmt="simple"))
        print()

        print("=" * 80)
        print("\n✨ Analysis Complete!\n")
        print("Note: This analysis is for educational purposes only.")
        print("Always conduct your own research before making investment decisions.")
        print("=" * 80)

    def _get_rating(self, score: float) -> str:
        """Convert numeric score to rating."""
        if score >= 80:
            return "⭐⭐⭐⭐⭐ Excellent"
        elif score >= 70:
            return "⭐⭐⭐⭐ Good"
        elif score >= 60:
            return "⭐⭐⭐ Moderate"
        elif score >= 50:
            return "⭐⭐ Fair"
        else:
            return "⭐ Poor"


def main():
    """Main entry point for the agent."""
    parser = argparse.ArgumentParser(
        description='Stock Options Analysis Agent for LEAPS Assessment',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python stock_options_agent.py AAPL
  python stock_options_agent.py MSFT
  python stock_options_agent.py GOOGL

The agent will analyze the stock's 10-year financial history and provide
a comprehensive LEAPS suitability assessment.
        """
    )

    parser.add_argument('ticker', type=str, help='Stock ticker symbol (e.g., AAPL, MSFT)')
    parser.add_argument('--years', type=int, default=10, help='Years of historical data to analyze (default: 10)')

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    # Create and run the agent
    agent = StockOptionsAgent(args.ticker)
    try:
        agent.run_analysis()
    except KeyboardInterrupt:
        print("\n\n❌ Analysis interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
