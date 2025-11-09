#!/bin/bash
# Script to run tests in Docker

set -e

echo "Running CourtReserve tests in Docker..."

# Function to display usage
usage() {
    echo "Usage: $0 [unit|integration|all]"
    echo "  unit        - Run unit tests only"
    echo "  integration - Run integration tests only"
    echo "  all         - Run all tests (default)"
    exit 1
}

# Parse command line argument
TEST_TYPE="${1:-all}"

case "$TEST_TYPE" in
    unit)
        echo "Running unit tests..."
        docker-compose run --rm test-unit
        ;;
    integration)
        echo "Running integration tests..."
        docker-compose up --build --abort-on-container-exit test-integration
        docker-compose down
        ;;
    all)
        echo "Running all tests..."
        docker-compose up --build --abort-on-container-exit test
        docker-compose down
        ;;
    *)
        echo "Error: Unknown test type '$TEST_TYPE'"
        usage
        ;;
esac

echo "Tests completed!"
