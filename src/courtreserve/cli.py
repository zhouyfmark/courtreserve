"""Command-line interface for courtreserve."""

import argparse
import logging
import sys
from typing import Optional

from courtreserve.booking import CourtBooker
from courtreserve.config import BookingConfig


def setup_logging(verbose: bool = False):
    """Configure logging for the application."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("courtreserve.log")
        ]
    )


def main(args: Optional[list[str]] = None) -> int:
    """Main entry point for the CLI.
    
    Args:
        args: Command-line arguments (defaults to sys.argv)
        
    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    parser = argparse.ArgumentParser(
        description="Automate tennis court booking"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging"
    )
    parser.add_argument(
        "--url",
        help="Booking site URL (overrides env var)"
    )
    parser.add_argument(
        "--username",
        help="Username (overrides env var)"
    )
    parser.add_argument(
        "--password",
        help="Password (overrides env var)"
    )
    parser.add_argument(
        "--date",
        help="Preferred date (YYYY-MM-DD)"
    )
    parser.add_argument(
        "--time",
        help="Preferred time (HH:MM)"
    )
    parser.add_argument(
        "--court",
        help="Preferred court name/number"
    )
    
    parsed_args = parser.parse_args(args)
    setup_logging(parsed_args.verbose)
    
    logger = logging.getLogger(__name__)
    logger.info("Starting CourtReserve")
    
    try:
        # Load configuration
        config = BookingConfig.from_env()
        
        # Override with CLI arguments if provided
        if parsed_args.url:
            config.site_url = parsed_args.url
        if parsed_args.username:
            config.username = parsed_args.username
        if parsed_args.password:
            config.password = parsed_args.password
        if parsed_args.date:
            config.preferred_date = parsed_args.date
        if parsed_args.time:
            config.preferred_time = parsed_args.time
        if parsed_args.court:
            config.preferred_court = parsed_args.court
        
        # Run booking workflow
        booker = CourtBooker(config)
        try:
            result = booker.run_booking_workflow()
            logger.info(f"Booking completed successfully: {result}")
            return 0
        finally:
            booker.close()
            
    except Exception as e:
        logger.error(f"Booking failed: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
