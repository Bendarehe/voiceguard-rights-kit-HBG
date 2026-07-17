.PHONY: install install-dev run test lint format typecheck security validate docs docs-build ci clean

PYTHON ?= python3

install:
	$(PYTHON) -m pip install -e .

install-dev:
	$(PYTHON) -m pip install -e ".[dev,docs]"

run:
	uvicorn app.main:app --reload

test:
	pytest

lint:
	ruff check .
	ruff format --check .

format:
	ruff check --fix .
	ruff format .

typecheck:
	mypy app scripts tests

security:
	bandit -q -r app scripts

validate:
	$(PYTHON) scripts/validate_sources.py
	$(PYTHON) scripts/check_regulatory_dates.py

docs:
	mkdocs serve

docs-build:
	mkdocs build --strict

ci: lint typecheck security test validate docs-build

clean:
	find . -name '__pycache__' -type d -prune -exec rm -rf {} +
	find . -name '.pytest_cache' -type d -prune -exec rm -rf {} +
	find . -name '*.pyc' -delete
	find . -name '.DS_Store' -delete
