# CourtReserve

Automated tennis court booking system - a Python script to book tennis courts online.

## Features

- Automated court booking with configurable preferences
- Retry logic for handling unavailable courts
- Comprehensive unit and integration tests
- Docker support for isolated test execution
- CLI interface with environment variable configuration
- Multiple linting and formatting tools for code quality

## Quick Start

### Prerequisites

**Required:**
- Python 3.10 or higher

**Optional:**
- Docker and Docker Compose (only needed for running tests in isolated containers)

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/zhouyfmark/courtreserve.git
cd courtreserve
```

2. **Create and activate a virtual environment:**
```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate     # On Windows
```

3. **Install dependencies:**
```bash
# For development (recommended)
make install-dev

# Or for production only
make install
```

4. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env with your credentials
```

5. **Verify installation:**
```bash
python --version  # Should be 3.10+
make test        # Run tests
```

## Usage

### Running the Script

```bash
# Using Python module
python -m courtreserve

# Using installed command
courtreserve

# With CLI arguments
courtreserve --url https://booking.example.com \
             --username your_user \
             --password your_pass \
             --date 2025-11-15 \
             --time 18:00 \
             --court "Court 1"

# With verbose logging
courtreserve --verbose
```

### Configuration

Configuration can be set via environment variables or CLI arguments:

**Environment Variables:**
- `COURT_SITE_URL` - Booking website URL
- `COURT_USERNAME` - Your username
- `COURT_PASSWORD` - Your password
- `COURT_PREFERRED_COURT` - Preferred court name/number
- `COURT_PREFERRED_TIME` - Preferred time (HH:MM)
- `COURT_PREFERRED_DATE` - Preferred date (YYYY-MM-DD)
- `COURT_MAX_RETRIES` - Maximum retry attempts (default: 3)
- `COURT_RETRY_DELAY` - Delay between retries in seconds (default: 5)

See `src/courtreserve/config.py` for more details.

## Development

### Daily Development Workflow

**Before Making Changes:**
```bash
# Check current code quality
make check
```

**During Development:**
```bash
# Format your code automatically
make format

# Run specific linters as needed
make lint-ruff    # Fast feedback
make lint-mypy    # Type checking
```

**Before Committing:**
```bash
# Run all checks and tests
make check && make test
```

### Running Tests

```bash
# Run all tests
make test

# Run only unit tests
make test-unit

# Run only integration tests
make test-integration

# Run tests with coverage report
make test-coverage
```

**Using pytest directly:**
```bash
# All tests
pytest tests/ -v

# Unit tests only
pytest tests/unit/ -v

# Integration tests only
pytest tests/integration/ -v -m integration

# Specific test file
pytest tests/unit/test_booking.py -v

# Specific test
pytest tests/unit/test_booking.py::TestCourtBooker::test_authenticate_success -v

# With coverage
pytest tests/ -v --cov=courtreserve --cov-report=html
```

**Using Docker (optional, requires Docker installation):**
```bash
# Run all tests in Docker using Makefile
make test-docker

# Or using run-tests.sh script
./run-tests.sh all      # Run all tests
./run-tests.sh unit     # Run unit tests only
./run-tests.sh integration  # Run integration tests only

# Or using docker-compose directly (v1)
docker-compose up --build test
docker-compose down

# Or using docker compose (v2)
docker compose up --build test
docker compose down
```

> **Note:** Docker is not required for development. All tests can be run locally using `make test` or `pytest`.

### Code Quality

The project uses multiple linting and formatting tools to maintain code quality.

#### Formatting

```bash
# Format code with black and ruff
make format

# Check formatting without making changes
make format-check
```

**Tool-Specific Usage:**

**Black (Code Formatter):**
```bash
black src/courtreserve/booking.py    # Format specific file
black --check src/                    # Check without formatting
```

**Ruff (Fast Linter & Formatter):**
```bash
ruff check src/courtreserve/booking.py   # Check specific file
ruff check --fix src/                     # Auto-fix issues
ruff check --show-settings                # Show all rules
```

#### Linting

```bash
# Run all linters (ruff, mypy, pylint)
make lint

# Run individual linters
make lint-ruff      # Fast linter and code quality checker
make lint-mypy      # Static type checker
make lint-pylint    # Comprehensive code analysis
```

**Tool-Specific Usage:**

**Mypy (Type Checker):**
```bash
mypy src/courtreserve/booking.py    # Check specific file
mypy --verbose src/                  # Check with verbose output
```

**Pylint (Comprehensive Analysis):**
```bash
pylint src/courtreserve/booking.py       # Check specific file
pylint --reports=y src/courtreserve/     # Generate detailed report
```

#### Combined Check (CI)

```bash
# Run format check + all linters
make check
```

### Cleanup

```bash
# Remove build artifacts, caches, and test outputs
make clean
```

### Common Make Commands Reference

| Command | Description | When to Use |
|---------|-------------|-------------|
| `make install` | Install production dependencies | Initial setup |
| `make install-dev` | Install development dependencies | Development setup |
| `make format` | Auto-format code | After writing new code |
| `make format-check` | Check formatting | In CI or before commit |
| `make lint` | Run all linters | Before committing |
| `make test-unit` | Run unit tests | Quick feedback loop |
| `make test` | Run all tests | Before pushing |
| `make test-coverage` | Run tests with coverage | Check test coverage |
| `make check` | Format check + lint | Before committing |
| `make clean` | Clean artifacts | When things feel messy |

## Troubleshooting

### Import Errors in Tests
```bash
# Ensure package is in development mode
pip install -e .
```

### Linter Conflicts
If linters disagree:
1. Black and Ruff are configured to match (line-length: 100)
2. Pylint respects Black's formatting
3. Run `make format` first, then `make lint`

### Docker Issues

**Note:** Docker is optional. If you don't have Docker installed, you can run all tests locally using `make test`.

If you have Docker and encounter issues:
```bash
# Check if Docker is installed
docker --version

# Clean up Docker resources (requires Docker v1)
docker-compose down -v

# Or for Docker v2
docker compose down -v

# Clean Docker system
docker system prune -f

# Rebuild containers
docker-compose build --no-cache  # Docker v1
docker compose build --no-cache  # Docker v2
make test-docker
```

### Tests Failing
1. Ensure all dependencies are installed: `make install-dev`
2. Verify package is installed in editable mode: `pip install -e .`
3. Check Python version: Requires Python 3.10+

## IDE Integration

### VS Code
Recommended extensions:
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)
- Ruff (charliermarsh.ruff)
- Black Formatter (ms-python.black-formatter)

Settings will be picked up from `pyproject.toml`.

### PyCharm
All tools are configured in `pyproject.toml` and `.pylintrc`.
PyCharm will automatically detect these configurations.

## Performance Tips

```bash
# Run linters in parallel (fast feedback)
make lint-ruff & make lint-mypy & wait

# Skip slow tests during development
pytest tests/unit/ -v -m "not slow"

# Use pytest-xdist for parallel test execution
pip install pytest-xdist
pytest tests/ -n auto
```

## Project Structure

```
courtreserve/
├── src/
│   └── courtreserve/
│       ├── __init__.py
│       ├── __main__.py
│       ├── booking.py      # Core booking logic
│       ├── cli.py          # Command-line interface
│       └── config.py       # Configuration management
├── tests/
│   ├── unit/               # Unit tests
│   ├── integration/        # Integration tests
│   ├── mock_service/       # Mock service for testing
│   └── conftest.py         # Shared test fixtures
├── .pylintrc              # Pylint configuration
├── docker-compose.yml     # Docker test environment
├── Dockerfile             # Docker image for tests
├── Makefile              # Development commands
├── pyproject.toml        # Project configuration and tool settings
├── requirements.txt      # Production dependencies
└── requirements-dev.txt  # Development dependencies
```

## Contributing

Contributions are welcome! Please ensure:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linters: `make check && make test`
5. All tests pass with >90% coverage
6. Code is properly formatted: `make format`
7. No linting errors: `make lint`
8. Submit a pull request

### Adding New Features

1. Create feature branch from `main`
2. Implement changes in `src/courtreserve/`
3. Add unit tests in `tests/unit/`
4. Add integration tests in `tests/integration/` if needed
5. Run `make check && make test`
6. Commit and push
7. Create pull request

## License

[Add your license here]

