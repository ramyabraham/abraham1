# Quick Start Guide

## Installation

### Option 1: Automated Setup (Recommended)

```bash
# Make the setup script executable
chmod +x setup.sh

# Run the setup
./setup.sh
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running the Agent

### Basic Usage

```bash
# Activate the virtual environment (if not already active)
source venv/bin/activate

# Run the agent
python stock_options_agent.py <TICKER_SYMBOL>
```

### Examples

```bash
# Analyze Apple
python stock_options_agent.py AAPL

# Analyze Microsoft
python stock_options_agent.py MSFT

# Analyze Tesla
python stock_options_agent.py TSLA
```

## What the Agent Does

1. **Fetches Data** from multiple sources:
   - Yahoo Finance (10 years of financial history)
   - Barchart.com (options data)
   - GuruFocus.com (financial strength metrics)

2. **Analyzes** the stock across 5 dimensions:
   - Financial Strength (30%)
   - Growth Potential (25%)
   - Valuation (20%)
   - Profitability (15%)
   - Price Momentum (10%)

3. **Provides** a comprehensive report with:
   - Overall LEAPS suitability score (0-100)
   - Buy/Hold/Avoid recommendation
   - Key strengths and concerns
   - Detailed financial metrics
   - Links to additional resources

## Understanding the Output

### Score Ranges

- **80-100**: STRONG BUY - Excellent LEAPS candidate
- **70-79**: BUY - Good LEAPS candidate
- **60-69**: MODERATE BUY - Acceptable with concerns
- **50-59**: HOLD - Mixed signals
- **40-49**: CAUTIOUS - Significant concerns
- **0-39**: AVOID - Not recommended for LEAPS

### Star Ratings

- ⭐⭐⭐⭐⭐ Excellent (80+)
- ⭐⭐⭐⭐ Good (70-79)
- ⭐⭐⭐ Moderate (60-69)
- ⭐⭐ Fair (50-59)
- ⭐ Poor (<50)

## Troubleshooting

### Network Issues

If you see errors like "CONNECT tunnel failed, response 403", this may be due to:
- Network restrictions or firewalls
- VPN or proxy settings
- Rate limiting from data sources

**Solutions**:
- Try again later
- Check your internet connection
- Disable VPN/proxy if active
- Ensure you're not rate-limited

### Module Not Found Errors

If you see "ModuleNotFoundError":
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Python Version Issues

The agent requires Python 3.8 or higher:
```bash
# Check your Python version
python3 --version

# Should show Python 3.8.x or higher
```

## Next Steps

- See [README.md](README.md) for full documentation
- Check [example_usage.py](example_usage.py) for programmatic usage
- Modify scoring weights in `analyzers/leaps_analyzer.py` to customize analysis

## Important Notes

- This tool is for **educational purposes only**
- **Not financial advice** - always do your own research
- Options trading involves **significant risk**
- Verify all data from primary sources before making decisions

## Support

For issues or questions:
1. Check this guide
2. Review the full [README.md](README.md)
3. Verify Python version (3.8+)
4. Ensure all dependencies are installed
