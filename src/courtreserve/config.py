"""Configuration management for court booking."""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class BookingConfig:
    """Configuration for tennis court booking."""
    
    # Court booking site details
    site_url: str
    username: str
    password: str
    
    # Booking preferences
    preferred_court: Optional[str] = None
    preferred_time: Optional[str] = None
    preferred_date: Optional[str] = None
    
    # Retry settings
    max_retries: int = 3
    retry_delay_seconds: int = 5
    
    @classmethod
    def from_env(cls) -> "BookingConfig":
        """Load configuration from environment variables."""
        return cls(
            site_url=os.getenv("COURT_SITE_URL", ""),
            username=os.getenv("COURT_USERNAME", ""),
            password=os.getenv("COURT_PASSWORD", ""),
            preferred_court=os.getenv("COURT_PREFERRED_COURT"),
            preferred_time=os.getenv("COURT_PREFERRED_TIME"),
            preferred_date=os.getenv("COURT_PREFERRED_DATE"),
            max_retries=int(os.getenv("COURT_MAX_RETRIES", "3")),
            retry_delay_seconds=int(os.getenv("COURT_RETRY_DELAY", "5")),
        )
