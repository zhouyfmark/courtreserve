"""Shared test fixtures and configuration."""

import pytest


@pytest.fixture
def sample_court_data():
    """Sample court data for testing."""
    return {
        "id": "court-1",
        "name": "Court 1",
        "surface": "Hard",
        "indoor": False,
        "available_slots": [
            {"time": "18:00", "duration": 60},
            {"time": "19:00", "duration": 60}
        ]
    }


@pytest.fixture
def sample_booking_response():
    """Sample booking response for testing."""
    return {
        "booking_id": "booking-123",
        "court_id": "court-1",
        "date": "2025-11-15",
        "time": "18:00",
        "duration": 60,
        "status": "confirmed",
        "confirmation_code": "ABC123"
    }
