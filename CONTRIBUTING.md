# Contributing to ratecard

## Development Setup

```bash
git clone https://github.com/izag8216/ratecard.git
cd ratecard
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest tests/ -v
pytest tests/ --cov=ratecard --cov-report=term-missing
```

## Code Style

- Python 3.10+
- Immutable dataclasses (frozen=True) for all data models
- Functions < 50 lines
- No hardcoded values
- Type hints on all public APIs

## Pull Request Process

1. Create a feature branch from `main`
2. Add tests for new functionality
3. Ensure all tests pass (`pytest tests/ -v`)
4. Maintain 80%+ test coverage
5. Use conventional commit messages (`feat:`, `fix:`, `docs:`)
