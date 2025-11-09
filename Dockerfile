# Docker image for running CourtReserve tests
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements files
COPY requirements.txt requirements-dev.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements-dev.txt

# Copy source code and tests
COPY src/ ./src/
COPY tests/ ./tests/
COPY pyproject.toml ./

# Install the package in development mode
RUN pip install -e .

# Default command runs all tests
CMD ["pytest", "-v", "--cov=courtreserve", "--cov-report=term-missing"]
