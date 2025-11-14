#!/bin/bash
# Run tests, checks, and linting

# Ensure the script exits if any command fails
set -e

# Run tests
echo "Running tests..."
pytest

# Run black formatting check
echo "Running black..."
black ripr-cli/

# Run ruff linting
echo "Running ruff linting..."
ruff check ripr-cli/

# Run mypy type checking
echo "Running mypy..."
mypy ripr-cli/

echo "All tests and checks passed successfully."
