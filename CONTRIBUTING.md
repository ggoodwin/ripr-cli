# Contributing to Media Downloader

Thank you for your interest in contributing to Media Downloader! This document provides guidelines and instructions for contributing.

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/ggoodwin/ripr-cli.git
   cd ripr-cli
   ```
3. Run the setup script:
   ```bash
   # Linux/Mac
   ./setup.sh

   # Windows
   setup.bat
   ```

## Development Workflow

1. Create a new branch for your feature/fix:
   ```bash
   git checkout -b feature-name
   ```

2. Make your changes

3. Run tests:
   ```bash
   make test
   ```

4. Format your code:
   ```bash
   make format
   ```

5. Run linters:
   ```bash
   make lint
   ```

6. Commit your changes:
   ```bash
   git commit -m "Description of changes"
   ```

7. Push to your fork:
   ```bash
   git push origin feature-name
   ```

8. Create a Pull Request

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all functions
- Format code with Black (line length: 100)
- Use Ruff for linting
- Write docstrings for all public functions and classes

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high test coverage
- Use pytest for testing

## Commit Messages

- Use clear, descriptive commit messages
- Start with a verb in present tense (e.g., "Add", "Fix", "Update")
- Keep the first line under 50 characters
- Add detailed description if needed

## Pull Request Guidelines

- Provide a clear description of the changes
- Reference any related issues
- Ensure all tests pass
- Update documentation if needed
- Keep PRs focused on a single feature/fix

## Questions?

Feel free to open an issue for any questions or clarifications.
