#!/bin/bash
# Setup script for Stock Options Analysis Agent

echo "=================================="
echo "Stock Options Analysis Agent Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo ""
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "Error: Failed to create virtual environment"
    exit 1
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo ""
echo "=================================="
echo "Setup complete!"
echo "=================================="
echo ""
echo "To use the agent:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the agent:"
echo "   python stock_options_agent.py <TICKER>"
echo ""
echo "Example:"
echo "   python stock_options_agent.py AAPL"
echo ""
echo "=================================="
