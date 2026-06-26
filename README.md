# repo-vfyvs8tj

A Python utility library with comprehensive test coverage.

## Modules

- **src/utils/** — String manipulation, math utilities, and input validation
- **src/models/** — Data models (User, Product)
- **src/services/** — Service layer (UserService, InventoryService)

## Setup

```bash
pip install -e ".[dev]"
```

## Running Tests

```bash
python -m pytest
```

## Coverage Report

```bash
python -m pytest --cov=src --cov-report=term-missing
```
