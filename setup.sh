#!/bin/bash
# Setup script for Media Downloader development environment

set -e

echo "==================================="
echo "Media Downloader Setup"
echo "==================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements-dev.txt

# Install package in development mode
echo ""
echo "Installing package in development mode..."
pip install -e .

echo ""
echo "==================================="
echo "Setup complete!"
echo "==================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run the CLI:"
echo "  ripr --help"
echo ""
echo "To run tests:"
echo "  pytest"
echo ""
