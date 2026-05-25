# Contributing to stripe-mcp-python

Thanks for your interest in contributing! Here's how to get started.

## Development Setup

```bash
git clone https://github.com/mukanzibruce/stripe-mcp-python.git
cd stripe-mcp-python
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -e ".[dev]"
```

## Code Quality

We use `ruff` for linting/formatting and `mypy` for type checking:

```bash
ruff check src/ tests/
ruff format src/ tests/
mypy src/stripe_mcp/
```

## Testing

```bash
# Unit tests (no API key needed)
pytest tests/unit/ -v

# Integration tests (needs STRIPE_API_KEY with test key)
STRIPE_API_KEY=sk_test_... pytest tests/integration/ -m integration -v
```

## Adding a New Tool

1. Add the Pydantic input model to `src/stripe_mcp/models/inputs.py`
2. Add the tool function to the appropriate module in `src/stripe_mcp/tools/`
3. Add the tool's scope mapping to `src/stripe_mcp/auth/scopes.py`
4. Add a unit test in `tests/unit/`
5. Update the tool table in `README.md`

## Pull Request Process

1. Create a feature branch from `main`
2. Write tests for your changes
3. Ensure `ruff check`, `ruff format --check`, and `pytest` all pass
4. Submit a PR with a clear description of the change
