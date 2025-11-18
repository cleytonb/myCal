"""
Date and time parsing utilities.
Supports both absolute dates (YYYY-MM-DD) and relative dates (today, tomorrow, next monday).
"""

from datetime import datetime, timedelta
import re
from typing import Tuple


class DateParser:
    """Parse various date and time formats."""

    WEEKDAYS = {
        'monday': 0, 'mon': 0,
        'tuesday': 1, 'tue': 1, 'tues': 1,
        'wednesday': 2, 'wed': 2,
        'thursday': 3, 'thu': 3, 'thur': 3, 'thurs': 3,
        'friday': 4, 'fri': 4,
        'saturday': 5, 'sat': 5,
        'sunday': 6, 'sun': 6
    }

    @staticmethod
    def parse_date(date_string: str) -> datetime:
        """Parse a date string into a datetime object.

        Supports formats:
        - Absolute: YYYY-MM-DD, YYYY/MM/DD, MM/DD/YYYY
        - Relative: today, tomorrow, yesterday
        - Weekday: monday, next monday, this friday
        - Relative days: +3, -2 (days from today)

        Args:
            date_string: Date string to parse

        Returns:
            datetime object set to midnight of the parsed date

        Raises:
            ValueError: If date format is not recognized
        """
        date_string = date_string.lower().strip()
        now = datetime.now()

        # Handle relative keywords
        if date_string == 'today':
            return now.replace(hour=0, minute=0, second=0, microsecond=0)
        elif date_string == 'tomorrow':
            return (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        elif date_string == 'yesterday':
            return (now - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)

        # Handle relative days (+3, -2)
        if re.match(r'^[+-]\d+$', date_string):
            days = int(date_string)
            return (now + timedelta(days=days)).replace(hour=0, minute=0, second=0, microsecond=0)

        # Handle weekdays
        weekday_match = re.match(r'^(next|this)?\s*(' + '|'.join(DateParser.WEEKDAYS.keys()) + r')$', date_string)
        if weekday_match:
            modifier = weekday_match.group(1)  # 'next', 'this', or None
            weekday_name = weekday_match.group(2)
            target_weekday = DateParser.WEEKDAYS[weekday_name]
            return DateParser._get_next_weekday(now, target_weekday, modifier == 'next')

        # Handle absolute dates
        # Try YYYY-MM-DD or YYYY/MM/DD
        for separator in ['-', '/']:
            try:
                parts = date_string.split(separator)
                if len(parts) == 3:
                    # Check if first part is year (4 digits)
                    if len(parts[0]) == 4:
                        # YYYY-MM-DD format
                        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
                    else:
                        # MM/DD/YYYY format
                        month, day, year = int(parts[0]), int(parts[1]), int(parts[2])
                        # Handle 2-digit years
                        if year < 100:
                            year += 2000

                    return datetime(year, month, day, 0, 0, 0)
            except (ValueError, IndexError):
                continue

        raise ValueError(f"Unable to parse date: '{date_string}'. "
                        f"Supported formats: YYYY-MM-DD, MM/DD/YYYY, today, tomorrow, monday, next friday, +3, -2")

    @staticmethod
    def parse_time(time_string: str) -> Tuple[int, int]:
        """Parse a time string into hours and minutes.

        Supports formats:
        - HH:MM (24-hour)
        - HH:MM AM/PM (12-hour)
        - HHMM (24-hour without colon)
        - H AM/PM (12-hour)

        Args:
            time_string: Time string to parse

        Returns:
            Tuple of (hours, minutes)

        Raises:
            ValueError: If time format is not recognized
        """
        time_string = time_string.strip().lower()

        # Check for AM/PM
        is_pm = time_string.endswith('pm')
        is_am = time_string.endswith('am')

        if is_am or is_pm:
            time_string = time_string[:-2].strip()

        # Parse HH:MM or HHMM
        if ':' in time_string:
            parts = time_string.split(':')
            if len(parts) != 2:
                raise ValueError(f"Invalid time format: '{time_string}'")
            hours = int(parts[0])
            minutes = int(parts[1])
        else:
            # No colon - could be HHMM or just H
            if len(time_string) <= 2:
                hours = int(time_string)
                minutes = 0
            elif len(time_string) == 4:
                hours = int(time_string[:2])
                minutes = int(time_string[2:])
            else:
                raise ValueError(f"Invalid time format: '{time_string}'")

        # Handle AM/PM
        if is_pm and hours != 12:
            hours += 12
        elif is_am and hours == 12:
            hours = 0

        # Validate
        if not (0 <= hours < 24):
            raise ValueError(f"Hours must be between 0 and 23, got {hours}")
        if not (0 <= minutes < 60):
            raise ValueError(f"Minutes must be between 0 and 59, got {minutes}")

        return hours, minutes

    @staticmethod
    def parse_datetime(date_string: str, time_string: str) -> datetime:
        """Parse date and time strings into a single datetime object.

        Args:
            date_string: Date string
            time_string: Time string

        Returns:
            datetime object
        """
        date = DateParser.parse_date(date_string)
        hours, minutes = DateParser.parse_time(time_string)
        return date.replace(hour=hours, minute=minutes)

    @staticmethod
    def _get_next_weekday(from_date: datetime, target_weekday: int, force_next_week: bool = False) -> datetime:
        """Get the next occurrence of a specific weekday.

        Args:
            from_date: Starting date
            target_weekday: Target weekday (0=Monday, 6=Sunday)
            force_next_week: If True, always return next week's occurrence

        Returns:
            datetime object for the next occurrence
        """
        current_weekday = from_date.weekday()
        days_ahead = target_weekday - current_weekday

        if days_ahead < 0:  # Target day already happened this week
            days_ahead += 7
        elif days_ahead == 0:  # Today is the target day
            if force_next_week:
                days_ahead = 7
            else:
                # If it's still early in the day, use today; otherwise use next week
                # For simplicity, if "next monday" is used, go to next week
                if force_next_week:
                    days_ahead = 7

        return (from_date + timedelta(days=days_ahead)).replace(hour=0, minute=0, second=0, microsecond=0)

    @staticmethod
    def format_datetime(dt: datetime) -> str:
        """Format a datetime for display.

        Args:
            dt: datetime object

        Returns:
            Formatted string
        """
        return dt.strftime("%Y-%m-%d %H:%M")

    @staticmethod
    def format_datetime_verbose(dt: datetime) -> str:
        """Format a datetime verbosely for display.

        Args:
            dt: datetime object

        Returns:
            Formatted string like "Monday, Dec 25, 2025 at 2:00 PM"
        """
        return dt.strftime("%A, %b %d, %Y at %I:%M %p")
