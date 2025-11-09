"""Unit tests for CLI module."""

from unittest.mock import Mock, patch

import pytest

from courtreserve.cli import main


class TestCLI:
    """Test suite for command-line interface."""

    def test_main_with_help(self, capsys):
        """Test CLI help output."""
        with pytest.raises(SystemExit) as exc_info:
            main(["--help"])

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Automate tennis court booking" in captured.out

    @patch("courtreserve.cli.CourtBooker")
    def test_main_success(self, mock_booker_class):
        """Test successful CLI execution."""
        # Mock the booker instance
        mock_booker = Mock()
        mock_booker.run_booking_workflow.return_value = {
            "status": "confirmed",
            "court_id": "court-1",
        }
        mock_booker_class.return_value = mock_booker

        with patch.dict(
            "os.environ",
            {
                "COURT_SITE_URL": "https://example.com",
                "COURT_USERNAME": "testuser",
                "COURT_PASSWORD": "testpass",
            },
        ):
            exit_code = main([])

        assert exit_code == 0
        mock_booker.run_booking_workflow.assert_called_once()
        mock_booker.close.assert_called_once()

    @patch("courtreserve.cli.CourtBooker")
    def test_main_failure(self, mock_booker_class):
        """Test CLI execution with booking failure."""
        # Mock the booker to raise an exception
        mock_booker = Mock()
        mock_booker.run_booking_workflow.side_effect = Exception("Booking failed")
        mock_booker_class.return_value = mock_booker

        with patch.dict(
            "os.environ",
            {
                "COURT_SITE_URL": "https://example.com",
                "COURT_USERNAME": "testuser",
                "COURT_PASSWORD": "testpass",
            },
        ):
            exit_code = main([])

        assert exit_code == 1

    @patch("courtreserve.cli.CourtBooker")
    def test_main_with_cli_args(self, mock_booker_class):
        """Test CLI with command-line arguments."""
        mock_booker = Mock()
        mock_booker.run_booking_workflow.return_value = {"status": "confirmed"}
        mock_booker_class.return_value = mock_booker

        exit_code = main(
            [
                "--url",
                "https://test.com",
                "--username",
                "cliuser",
                "--password",
                "clipass",
                "--date",
                "2025-11-20",
                "--time",
                "19:00",
                "--court",
                "Court 2",
                "--verbose",
            ]
        )

        assert exit_code == 0

        # Verify config was created with CLI args
        call_args = mock_booker_class.call_args
        config = call_args[0][0]
        assert config.site_url == "https://test.com"
        assert config.username == "cliuser"
        assert config.password == "clipass"
        assert config.preferred_date == "2025-11-20"
        assert config.preferred_time == "19:00"
        assert config.preferred_court == "Court 2"
