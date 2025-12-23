# Stock Options Analysis Agent for LEAPS

A comprehensive Python agent that analyzes publicly traded companies for LEAPS (Long-term Equity Anticipation Securities) options trading suitability by reviewing 10 years of financial history from multiple sources.

## Features

- **Multi-Source Data Collection**: Fetches financial data from:
  - Yahoo Finance (primary data source)
  - Barchart.com (options and technical data)
  - GuruFocus.com (financial strength and valuation metrics)

- **Comprehensive Analysis**: Evaluates stocks across 5 key dimensions:
  - Financial Strength (30% weight)
  - Growth Potential (25% weight)
  - Valuation (20% weight)
  - Profitability (15% weight)
  - Price Momentum (10% weight)

- **10-Year Historical Review**: Analyzes long-term trends and financial stability

- **Clear Recommendations**: Provides actionable buy/hold/avoid recommendations specifically for LEAPS trading

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository

2. Install required dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install requests beautifulsoup4 lxml pandas numpy yfinance python-dotenv tabulate
```

## Usage

### Basic Usage

Run the agent with a stock ticker symbol:

```bash
python stock_options_agent.py AAPL
```

### Examples

```bash
# Analyze Apple
python stock_options_agent.py AAPL

# Analyze Microsoft
python stock_options_agent.py MSFT

# Analyze Amazon
python stock_options_agent.py AMZN

# Analyze Google (Alphabet)
python stock_options_agent.py GOOGL

# Analyze Tesla
python stock_options_agent.py TSLA
```

### Command-Line Options

```bash
python stock_options_agent.py <TICKER> [--years YEARS]

Arguments:
  ticker              Stock ticker symbol (required)

Options:
  --years YEARS       Years of historical data to analyze (default: 10)
  -h, --help          Show help message
```

## Output

The agent provides a comprehensive report including:

### 1. Company Overview
- Basic company information
- Market capitalization
- Current stock price
- 52-week price range

### 2. Key Financial Metrics
- P/E Ratio, Forward P/E, PEG Ratio
- Price-to-Book ratio
- Debt-to-Equity ratio
- Current Ratio
- Beta (volatility)

### 3. Profitability & Returns
- Profit Margin
- Operating Margin
- Return on Equity (ROE)
- Return on Assets (ROA)

### 4. Growth Metrics
- Revenue Growth
- Earnings Growth
- Analyst Target Price
- Analyst Recommendations

### 5. LEAPS Suitability Scores
- Individual scores for each category (0-100)
- Overall weighted score
- Star ratings for each category

### 6. Recommendation
Clear buy/hold/avoid recommendation for LEAPS:
- **STRONG BUY** (80-100): Excellent LEAPS candidate
- **BUY** (70-79): Good LEAPS candidate
- **MODERATE BUY** (60-69): Acceptable with some concerns
- **HOLD** (50-59): Mixed signals
- **CAUTIOUS** (40-49): Significant concerns
- **AVOID** (<40): Not recommended for LEAPS

### 7. Key Strengths & Concerns
- Top 3 strengths of the company
- Top 3 areas of concern

### 8. Detailed Criteria Analysis
- In-depth assessment of financial stability
- Growth trajectory analysis
- Valuation assessment
- Profitability analysis

### 9. Additional Resources
- Direct links to detailed information on:
  - Yahoo Finance
  - Barchart.com
  - GuruFocus.com

## Understanding LEAPS

**LEAPS** (Long-term Equity Anticipation Securities) are options contracts with expiration dates longer than one year, typically ranging from 1-3 years.

### Why LEAPS?
- Lower capital requirement compared to buying stock
- Limited risk (premium paid)
- Leverage potential gains
- Time for thesis to play out

### Ideal LEAPS Candidates
The agent looks for companies with:
1. **Strong Financial Foundation**: Low debt, healthy cash flow
2. **Consistent Growth**: Revenue and earnings growth over time
3. **Reasonable Valuation**: Not overpriced relative to growth
4. **High Profitability**: Strong margins and returns
5. **Positive Momentum**: Upward price trends

## Data Sources

### Yahoo Finance
- Primary source for financial statements
- Historical price data
- Key financial ratios
- Analyst recommendations

### Barchart.com
- Options chain data
- Technical indicators
- Trading activity metrics

### GuruFocus.com
- Financial strength metrics
- Piotroski F-Score
- Altman Z-Score
- Value investing metrics

## Limitations & Disclaimers

⚠️ **IMPORTANT DISCLAIMERS**:

1. **Not Financial Advice**: This tool is for educational and research purposes only
2. **Do Your Own Research**: Always verify data and conduct additional research
3. **No Guarantees**: Past performance does not guarantee future results
4. **Risk Warning**: Options trading involves significant risk of loss
5. **Data Accuracy**: Data is sourced from public APIs and may not be real-time
6. **Web Scraping**: Some data sources may change their structure, affecting scraping

## Technical Details

### Project Structure

```
stock-options-agent/
├── stock_options_agent.py       # Main agent script
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── data_fetchers/              # Data fetching modules
│   ├── __init__.py
│   ├── yahoo_finance.py        # Yahoo Finance integration
│   ├── barchart.py             # Barchart.com integration
│   └── gurufocus.py            # GuruFocus.com integration
└── analyzers/                  # Analysis modules
    ├── __init__.py
    └── leaps_analyzer.py       # LEAPS analysis logic
```

### Scoring Methodology

The overall LEAPS suitability score is calculated using weighted averages:

- **Financial Strength** (30%): Debt levels, liquidity, returns
- **Growth Potential** (25%): Revenue/earnings growth, PEG ratio
- **Valuation** (20%): P/E, P/B, price vs target
- **Profitability** (15%): Margins, ROE, ROA
- **Momentum** (10%): Price trends, moving averages

Each category is scored 0-100, then weighted to produce the final score.

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError`
- **Solution**: Install all dependencies with `pip install -r requirements.txt`

**Issue**: No data returned for ticker
- **Solution**: Verify the ticker symbol is correct and the stock is publicly traded

**Issue**: Rate limiting or connection errors
- **Solution**: Wait a few minutes and try again. Some data sources may rate-limit requests

**Issue**: Import errors
- **Solution**: Ensure you're running from the project root directory

## Contributing

Contributions are welcome! Areas for improvement:
- Additional data sources
- More sophisticated analysis algorithms
- Options Greeks analysis
- Sector-specific scoring adjustments
- Historical backtesting

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions:
1. Check the documentation above
2. Verify your Python version (3.8+)
3. Ensure all dependencies are installed
4. Check that ticker symbols are valid

## Example Output

```
================================================================================
  STOCK OPTIONS ANALYSIS AGENT - LEAPS ASSESSMENT
================================================================================

Analyzing: AAPL
Date: 2025-12-23 14:30:00

================================================================================

📊 Fetching data from Yahoo Finance...
✓ Retrieved metrics for Apple Inc.
  Sector: Technology
  Industry: Consumer Electronics

📈 COMPANY OVERVIEW
--------------------------------------------------------------------------------
Current Price:        $180.50
Market Cap:           $2.8T
52-Week Range:        $164.08 - $199.62

⭐ LEAPS SUITABILITY SCORES
--------------------------------------------------------------------------------
Financial Strength     85.0/100    ⭐⭐⭐⭐⭐ Excellent
Growth Potential       78.0/100    ⭐⭐⭐⭐ Good
Valuation             72.0/100    ⭐⭐⭐⭐ Good
Profitability         88.0/100    ⭐⭐⭐⭐⭐ Excellent
Momentum              75.0/100    ⭐⭐⭐⭐ Good

OVERALL SCORE         80.2/100    ⭐⭐⭐⭐⭐ Excellent

🎯 RECOMMENDATION
--------------------------------------------------------------------------------

  STRONG BUY - Excellent LEAPS candidate
```

## Version History

- **v1.0.0** (2025-12-23): Initial release
  - Multi-source data fetching
  - Comprehensive LEAPS analysis
  - Scoring system with weighted categories
  - Detailed reporting

---

**Remember**: Always practice responsible trading and never invest more than you can afford to lose.
