"""Unit tests for booking module."""

import pytest
from unittest.mock import Mock, patch

from courtreserve.booking import (
    CourtBooker,
    BookingError,
    AuthenticationError,
    CourtNotAvailableError
)
from courtreserve.config import BookingConfig


@pytest.fixture
def basic_config():
    """Fixture providing a basic booking configuration."""
    return BookingConfig(
        site_url="https://example.com",
        username="testuser",
        password="testpass",
        preferred_date="2025-11-15",
        preferred_time="18:00",
        preferred_court="Court 1"
    )


class TestCourtBooker:
    """Test suite for CourtBooker."""
    
    def test_initialization(self, basic_config):
        """Test booker initialization."""
        booker = CourtBooker(basic_config)
        assert booker.config == basic_config
        assert booker.session is None
    
    def test_authenticate_success(self, basic_config):
        """Test successful authentication."""
        booker = CourtBooker(basic_config)
        result = booker.authenticate()
        assert result is True
    
    def test_authenticate_missing_credentials(self):
        """Test authentication with missing credentials."""
        config = BookingConfig(
            site_url="https://example.com",
            username="",
            password=""
        )
        booker = CourtBooker(config)
        
        with pytest.raises(AuthenticationError, match="Missing username or password"):
            booker.authenticate()
    
    def test_search_available_courts(self, basic_config):
        """Test searching for available courts."""
        booker = CourtBooker(basic_config)
        results = booker.search_available_courts(
            date="2025-11-15",
            time="18:00",
            court="Court 1"
        )
        
        # Currently returns empty list (placeholder)
        assert isinstance(results, list)
    
    def test_book_court(self, basic_config):
        """Test booking a court."""
        booker = CourtBooker(basic_config)
        result = booker.book_court(
            court_id="court-1",
            date="2025-11-15",
            time="18:00"
        )
        
        assert result["court_id"] == "court-1"
        assert result["date"] == "2025-11-15"
        assert result["time"] == "18:00"
        assert "status" in result
    
    def test_run_booking_workflow_no_courts(self, basic_config):
        """Test workflow when no courts are available."""
        booker = CourtBooker(basic_config)
        
        # Mock methods to simulate no courts available
        booker.authenticate = Mock(return_value=True)
        booker.search_available_courts = Mock(return_value=[])
        
        with pytest.raises(CourtNotAvailableError, match="No courts available"):
            booker.run_booking_workflow()
    
    def test_run_booking_workflow_success(self, basic_config):
        """Test successful booking workflow."""
        booker = CourtBooker(basic_config)
        
        # Mock methods to simulate successful booking
        booker.authenticate = Mock(return_value=True)
        booker.search_available_courts = Mock(return_value=[
            {"id": "court-1", "name": "Court 1", "time": "18:00"}
        ])
        booker.book_court = Mock(return_value={
            "court_id": "court-1",
            "date": "2025-11-15",
            "time": "18:00",
            "status": "confirmed"
        })
        
        result = booker.run_booking_workflow()
        
        assert result["status"] == "confirmed"
        booker.authenticate.assert_called_once()
        booker.search_available_courts.assert_called_once()
        booker.book_court.assert_called_once()
    
    def test_run_booking_workflow_with_retries(self, basic_config):
        """Test workflow with retry logic."""
        basic_config.max_retries = 2
        basic_config.retry_delay_seconds = 0  # No delay in tests
        booker = CourtBooker(basic_config)
        
        # Mock to fail once, then succeed
        booker.authenticate = Mock(return_value=True)
        booker.search_available_courts = Mock(side_effect=[
            [],  # First attempt: no courts
            [{"id": "court-1", "name": "Court 1"}]  # Second attempt: success
        ])
        booker.book_court = Mock(return_value={
            "court_id": "court-1",
            "status": "confirmed"
        })
        
        result = booker.run_booking_workflow()
        
        assert result["status"] == "confirmed"
        assert booker.search_available_courts.call_count == 2
    
    def test_close(self, basic_config):
        """Test closing the booker."""
        booker = CourtBooker(basic_config)
        # Should not raise any errors
        booker.close()
