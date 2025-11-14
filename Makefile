.PHONY: help install install-dev test lint format clean build run

help:
	@echo "Media Downloader - Development Commands"
	@echo ""
	@echo "make install      - Install production dependencies"
	@echo "make install-dev  - Install development dependencies"
	@echo "make test         - Run tests"
	@echo "make lint         - Run linters"
	@echo "make format       - Format code"
	@echo "make clean        - Clean build artifacts"
	@echo "make build        - Build distribution"
	@echo "make binary       - Build standalone binary"
	@echo "make run          - Run the CLI"

install:
	pip install -r requirements.txt
	pip install -e .

install-dev:
	pip install -r requirements-dev.txt
	pip install -e .

test:
	pytest -v --cov=ripr-cli --cov-report=term-missing

lint:
	ruff check ripr-cli/
	mypy ripr-cli/

format:
	black ripr-cli/ tests/
	ruff check --fix ripr-cli/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build:
	python -m build

binary:
	pyinstaller --onefile --name ripr ripr-cli/cli.py

run:
	ripr --help
