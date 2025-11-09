"""Integration test configuration and fixtures."""

import pytest


@pytest.fixture(scope="session")
def docker_services():
    """Fixture for Docker services used in integration tests.
    
    This fixture can be used to start/stop mock services in Docker
    for integration testing.
    """
    # Placeholder for Docker service management
    # In a real setup, this could use pytest-docker or similar
    yield
    # Cleanup code here


@pytest.fixture(scope="session")
def mock_booking_service_url():
    """URL for the mock booking service running in Docker."""
    # This would be the URL of a containerized mock service
    return "http://localhost:8080"
