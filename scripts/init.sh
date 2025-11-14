#!/bin/bash
# Shelll Script to Setup Environment

# Initialize Environment
echo "Initializing Environment..."
python3 -m venv venv
source venv/bin/activate

# Install Dependencies
echo "Installing Dependencies..."
pip install -r requirements.txt

# Initialize Dev Mode
echo "Initializing Dev Mode..."
pip install e .

# Install Dev Dependencies
echo "Installing Dev Dependencies..."
pip install -r requirements-dev.txt

echo "Environment Setup Complete!"
