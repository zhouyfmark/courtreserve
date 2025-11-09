.PHONY: help install install-dev test test-unit test-integration test-docker lint format check clean

# Python and tools from virtual environment if available
PYTHON := $(shell if [ -d ".venv" ]; then echo ".venv/bin/python"; else echo "python"; fi)
PYTEST := $(shell if [ -d ".venv" ]; then echo ".venv/bin/pytest"; else echo "pytest"; fi)
PIP := $(shell if [ -d ".venv" ]; then echo ".venv/bin/pip"; else echo "pip"; fi)
BLACK := $(shell if [ -d ".venv" ]; then echo ".venv/bin/black"; else echo "black"; fi)
RUFF := $(shell if [ -d ".venv" ]; then echo ".venv/bin/ruff"; else echo "ruff"; fi)
MYPY := $(shell if [ -d ".venv" ]; then echo ".venv/bin/mypy"; else echo "mypy"; fi)
PYLINT := $(shell if [ -d ".venv" ]; then echo ".venv/bin/pylint"; else echo "pylint"; fi)

# Default target
help:
	@echo "Available targets:"
	@echo "  install          - Install production dependencies"
	@echo "  install-dev      - Install development dependencies"
	@echo "  test             - Run all tests (unit + integration)"
	@echo "  test-unit        - Run unit tests only"
	@echo "  test-integration - Run integration tests only"
	@echo "  test-docker      - Run tests in Docker"
	@echo "  lint             - Run all linters (ruff, mypy, pylint)"
	@echo "  format           - Format code with black and ruff"
	@echo "  format-check     - Check code formatting without modifying"
	@echo "  check            - Run format check + all linters"
	@echo "  clean            - Remove build artifacts and caches"

# Installation
install:
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

install-dev:
	$(PIP) install -r requirements-dev.txt
	$(PIP) install -e .

# Testing
test:
	$(PYTEST) tests/ -v

test-unit:
	$(PYTEST) tests/unit/ -v

test-integration:
	$(PYTEST) tests/integration/ -v

test-docker:
	@command -v docker >/dev/null 2>&1 || { echo >&2 "Docker is not installed. Please install Docker to run tests in containers."; exit 1; }
	@command -v docker-compose >/dev/null 2>&1 && docker-compose up --build --abort-on-container-exit && docker-compose down || \
	docker compose up --build --abort-on-container-exit && docker compose down

test-coverage:
	$(PYTEST) tests/ --cov=courtreserve --cov-report=html --cov-report=term-missing

# Linting
lint: lint-ruff lint-mypy lint-pylint

lint-ruff:
	@echo "Running ruff..."
	$(RUFF) check src/ tests/

lint-mypy:
	@echo "Running mypy..."
	$(MYPY) src/

lint-pylint:
	@echo "Running pylint..."
	$(PYLINT) src/courtreserve/

# Formatting
format:
	@echo "Formatting with black..."
	$(BLACK) src/ tests/
	@echo "Formatting with ruff..."
	$(RUFF) check --fix src/ tests/

format-check:
	@echo "Checking format with black..."
	$(BLACK) --check src/ tests/
	@echo "Checking format with ruff..."
	$(RUFF) check src/ tests/

# Combined check (CI-friendly)
check: format-check lint
	@echo "All checks passed!"

# Cleanup
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "htmlcov" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name ".coverage" -delete 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
