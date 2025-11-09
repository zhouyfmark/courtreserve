"""Unit tests for configuration module."""

import os
import pytest

from courtreserve.config import BookingConfig


class TestBookingConfig:
    """Test suite for BookingConfig."""
    
    def test_config_initialization(self):
        """Test basic config initialization."""
        config = BookingConfig(
            site_url="https://example.com",
            username="testuser",
            password="testpass"
        )
        
        assert config.site_url == "https://example.com"
        assert config.username == "testuser"
        assert config.password == "testpass"
        assert config.max_retries == 3
        assert config.retry_delay_seconds == 5
    
    def test_config_with_preferences(self):
        """Test config with booking preferences."""
        config = BookingConfig(
            site_url="https://example.com",
            username="testuser",
            password="testpass",
            preferred_court="Court 1",
            preferred_time="18:00",
            preferred_date="2025-11-15"
        )
        
        assert config.preferred_court == "Court 1"
        assert config.preferred_time == "18:00"
        assert config.preferred_date == "2025-11-15"
    
    def test_config_from_env(self, monkeypatch):
        """Test loading config from environment variables."""
        monkeypatch.setenv("COURT_SITE_URL", "https://test.com")
        monkeypatch.setenv("COURT_USERNAME", "envuser")
        monkeypatch.setenv("COURT_PASSWORD", "envpass")
        monkeypatch.setenv("COURT_PREFERRED_COURT", "Court 2")
        monkeypatch.setenv("COURT_MAX_RETRIES", "5")
        
        config = BookingConfig.from_env()
        
        assert config.site_url == "https://test.com"
        assert config.username == "envuser"
        assert config.password == "envpass"
        assert config.preferred_court == "Court 2"
        assert config.max_retries == 5
    
    def test_config_from_env_defaults(self, monkeypatch):
        """Test default values when env vars are not set."""
        # Clear any existing env vars
        for key in ["COURT_SITE_URL", "COURT_USERNAME", "COURT_PASSWORD"]:
            monkeypatch.delenv(key, raising=False)
        
        config = BookingConfig.from_env()
        
        assert config.site_url == ""
        assert config.username == ""
        assert config.password == ""
        assert config.max_retries == 3
        assert config.retry_delay_seconds == 5
