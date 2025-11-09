"""Integration tests for end-to-end booking workflow."""

import os
import pytest

from courtreserve.booking import CourtBooker
from courtreserve.config import BookingConfig


@pytest.mark.integration
class TestBookingIntegration:
    """Integration tests for booking workflow."""
    
    @pytest.fixture
    def integration_config(self):
        """Load configuration for integration testing."""
        return BookingConfig(
            site_url=os.getenv("TEST_COURT_SITE_URL", "https://example.com"),
            username=os.getenv("TEST_COURT_USERNAME", "testuser"),
            password=os.getenv("TEST_COURT_PASSWORD", "testpass"),
            preferred_date="2025-11-15",
            preferred_time="18:00",
            max_retries=1
        )
    
    def test_authentication_integration(self, integration_config):
        """Test authentication against actual service (or mock service in Docker)."""
        booker = CourtBooker(integration_config)
        
        try:
            # This will test the actual authentication flow
            result = booker.authenticate()
            assert result is True
        finally:
            booker.close()
    
    @pytest.mark.slow
    def test_full_booking_workflow(self, integration_config):
        """Test the complete booking workflow end-to-end."""
        booker = CourtBooker(integration_config)
        
        try:
            # This test would run against a test environment or mock service
            # In Docker, this could run against a containerized test service
            
            # For now, this is a placeholder that tests the workflow structure
            # In real integration tests, you'd have a test booking service running
            
            # Authenticate
            booker.authenticate()
            
            # Search for courts
            courts = booker.search_available_courts(
                date=integration_config.preferred_date,
                time=integration_config.preferred_time
            )
            
            # Verify search returns a list (even if empty in placeholder)
            assert isinstance(courts, list)
            
        finally:
            booker.close()
    
    def test_error_handling_integration(self, integration_config):
        """Test error handling in integration scenarios."""
        # Test with invalid credentials
        bad_config = BookingConfig(
            site_url=integration_config.site_url,
            username="",
            password=""
        )
        booker = CourtBooker(bad_config)
        
        try:
            from courtreserve.booking import AuthenticationError
            with pytest.raises(AuthenticationError):
                booker.authenticate()
        finally:
            booker.close()
