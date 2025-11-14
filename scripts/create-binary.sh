#!/bin/bash
# Create an executable binary file

# Install prerequisites
echo "Installing prerequisites..."
pip install pyinstaller

# Build the executable
echo "Building executable..."
pyinstaller --onefile --name ripr ripr-cli/cli.py

# Test the executable
echo "Testing executable..."
./dist/ripr --version

echo "Executable created successfully!"
