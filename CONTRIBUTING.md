# Contributing to Google Maps Scraper

Thank you for considering contributing to Google Maps Scraper! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Follow ethical scraping practices
- Write clean, documented code
- Test your changes thoroughly

## How to Contribute

### Reporting Bugs

1. Check if the bug is already reported in Issues
2. Create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (Python version, OS, etc.)
   - Error messages and logs

### Suggesting Enhancements

1. Check existing issues and discussions
2. Create an issue describing:
   - The enhancement
   - Why it would be useful
   - Possible implementation approaches

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass: `pytest tests/`
6. Format code: `black .`
7. Lint code: `flake8 .`
8. Commit with clear messages
9. Push to your fork
10. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/google-maps-scraper.git
cd google-maps-scraper

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install dev dependencies
pip install pytest black flake8 mypy
```

## Code Style

- Follow PEP 8
- Use Black for formatting
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and small

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src

# Run specific test
pytest tests/test_scraper.py::test_search
```

## Documentation

- Update README.md for user-facing changes
- Add docstrings to new functions/classes
- Update API documentation if needed
- Include examples in docstrings

## Commit Messages

Use clear, descriptive commit messages:

```
feat: Add bulk export functionality
fix: Resolve rate limiting issue
docs: Update API documentation
test: Add tests for parser module
refactor: Simplify search query builder
```

## Questions?

Feel free to open an issue or discussion if you have questions!
