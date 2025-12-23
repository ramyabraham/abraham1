#!/usr/bin/env python3
"""
Example usage of the Stock Options Analysis Agent.

This script demonstrates how to use the agent programmatically
instead of via command line.
"""

from stock_options_agent import StockOptionsAgent


def analyze_multiple_stocks(tickers):
    """Analyze multiple stocks and compare results."""
    results = {}

    for ticker in tickers:
        print(f"\n{'='*80}")
        print(f"Analyzing {ticker}...")
        print(f"{'='*80}\n")

        try:
            agent = StockOptionsAgent(ticker)
            analysis = agent.run_analysis()
            results[ticker] = analysis
        except Exception as e:
            print(f"Error analyzing {ticker}: {e}")
            results[ticker] = None

        print("\n" + "="*80 + "\n")

    # Summary comparison
    print("\n" + "="*80)
    print("SUMMARY COMPARISON")
    print("="*80 + "\n")

    print(f"{'Ticker':<10} {'Score':<10} {'Recommendation':<50}")
    print("-" * 80)

    for ticker, analysis in results.items():
        if analysis:
            score = analysis.get('overall_score', 0)
            rec = analysis.get('recommendation', 'N/A')
            print(f"{ticker:<10} {score:<10.1f} {rec:<50}")
        else:
            print(f"{ticker:<10} {'N/A':<10} {'Analysis failed':<50}")

    print("\n" + "="*80)


def main():
    """Main function."""
    # Example 1: Analyze a single stock
    print("Example 1: Single Stock Analysis")
    print("-" * 80)
    agent = StockOptionsAgent("AAPL")
    agent.run_analysis()

    # Example 2: Analyze multiple stocks (uncomment to use)
    # print("\n\nExample 2: Multiple Stock Comparison")
    # print("-" * 80)
    # tickers = ["AAPL", "MSFT", "GOOGL", "AMZN"]
    # analyze_multiple_stocks(tickers)


if __name__ == "__main__":
    main()
