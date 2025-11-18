"""
EventKit Bridge - Direct integration with macOS Calendar via EventKit framework.
This module handles all interactions with the native Calendar.app database.
"""

import sys
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
import Foundation
import EventKit


class EventKitBridge:
    """Bridge to macOS EventKit framework for calendar operations."""

    def __init__(self):
        """Initialize the EventKit store and request calendar access."""
        self.store = EventKit.EKEventStore.alloc().init()
        self._request_access()

    def _request_access(self):
        """Request calendar access from the user."""
        # For macOS 10.14+, we need to request authorization
        if hasattr(EventKit, 'EKEntityTypeEvent'):
            # Modern API
            granted = [False]
            error = [None]

            def completion_handler(success, err):
                granted[0] = success
                error[0] = err

            # Request access synchronously
            self.store.requestAccessToEntityType_completion_(
                EventKit.EKEntityTypeEvent,
                completion_handler
            )

            # Give it a moment to process
            Foundation.NSRunLoop.currentRunLoop().runUntilDate_(
                Foundation.NSDate.dateWithTimeIntervalSinceNow_(0.1)
            )

            if not granted[0]:
                print("ERROR: Calendar access denied.", file=sys.stderr)
                print("Please grant calendar access in System Settings > Privacy & Security > Calendar", file=sys.stderr)
                sys.exit(1)

    def get_calendars(self) -> List[Dict[str, Any]]:
        """Get all available calendars.

        Returns:
            List of calendar dictionaries with 'id', 'title', 'color', and 'type'
        """
        calendars = self.store.calendarsForEntityType_(EventKit.EKEntityTypeEvent)
        result = []

        for calendar in calendars:
            result.append({
                'id': calendar.calendarIdentifier(),
                'title': calendar.title(),
                'color': self._color_to_hex(calendar.color()) if calendar.color() else None,
                'type': self._calendar_type_to_string(calendar.type()),
                'allows_modifications': calendar.allowsContentModifications()
            })

        return result

    def get_default_calendar(self) -> Optional[str]:
        """Get the default calendar ID for new events.

        Returns:
            Calendar ID string or None
        """
        default_cal = self.store.defaultCalendarForNewEvents()
        if default_cal:
            return default_cal.calendarIdentifier()
        return None

    def get_calendar_by_id(self, calendar_id: str):
        """Get calendar object by ID."""
        return self.store.calendarWithIdentifier_(calendar_id)

    def get_calendar_by_name(self, name: str):
        """Get calendar object by name (case-insensitive)."""
        calendars = self.store.calendarsForEntityType_(EventKit.EKEntityTypeEvent)
        for calendar in calendars:
            if calendar.title().lower() == name.lower():
                return calendar
        return None

    def create_event(
        self,
        title: str,
        start_date: datetime,
        duration_minutes: int = 60,
        description: Optional[str] = None,
        calendar_id: Optional[str] = None,
        location: Optional[str] = None
    ) -> str:
        """Create a new calendar event.

        Args:
            title: Event title
            start_date: Event start datetime
            duration_minutes: Event duration in minutes
            description: Optional event description
            calendar_id: Optional calendar ID (uses default if not specified)
            location: Optional location

        Returns:
            Event ID string

        Raises:
            Exception if event creation fails
        """
        event = EventKit.EKEvent.eventWithEventStore_(self.store)
        event.setTitle_(title)
        event.setStartDate_(self._datetime_to_nsdate(start_date))
        event.setEndDate_(self._datetime_to_nsdate(start_date + timedelta(minutes=duration_minutes)))

        if description:
            event.setNotes_(description)

        if location:
            event.setLocation_(location)

        # Set calendar
        if calendar_id:
            calendar = self.get_calendar_by_id(calendar_id)
            if not calendar:
                raise ValueError(f"Calendar with ID '{calendar_id}' not found")
        else:
            calendar = self.store.defaultCalendarForNewEvents()

        if not calendar:
            raise Exception("No calendar available for events")

        event.setCalendar_(calendar)

        # Save event
        error = None
        success = self.store.saveEvent_span_commit_error_(
            event,
            EventKit.EKSpanThisEvent,
            True,
            None
        )

        if not success:
            raise Exception(f"Failed to create event: {error}")

        return event.eventIdentifier()

    def list_events(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        calendar_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """List calendar events in a date range.

        Args:
            start_date: Start of date range (defaults to today)
            end_date: End of date range (defaults to 30 days from start)
            calendar_id: Optional calendar ID to filter by

        Returns:
            List of event dictionaries
        """
        # Default date range: today to 30 days from now
        if not start_date:
            start_date = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        if not end_date:
            end_date = start_date + timedelta(days=30)

        # Create predicate
        ns_start = self._datetime_to_nsdate(start_date)
        ns_end = self._datetime_to_nsdate(end_date)

        if calendar_id:
            calendar = self.get_calendar_by_id(calendar_id)
            if not calendar:
                raise ValueError(f"Calendar with ID '{calendar_id}' not found")
            calendars = [calendar]
        else:
            calendars = self.store.calendarsForEntityType_(EventKit.EKEntityTypeEvent)

        predicate = self.store.predicateForEventsWithStartDate_endDate_calendars_(
            ns_start, ns_end, calendars
        )

        events = self.store.eventsMatchingPredicate_(predicate)

        result = []
        for event in events:
            result.append({
                'id': event.eventIdentifier(),
                'title': event.title(),
                'start': self._nsdate_to_datetime(event.startDate()),
                'end': self._nsdate_to_datetime(event.endDate()),
                'description': event.notes() if event.notes() else None,
                'location': event.location() if event.location() else None,
                'calendar': event.calendar().title(),
                'calendar_id': event.calendar().calendarIdentifier(),
                'all_day': event.isAllDay()
            })

        return sorted(result, key=lambda x: x['start'])

    def get_event(self, event_id: str) -> Optional[Dict[str, Any]]:
        """Get a single event by ID.

        Args:
            event_id: Event identifier

        Returns:
            Event dictionary or None if not found
        """
        event = self.store.eventWithIdentifier_(event_id)
        if not event:
            return None

        return {
            'id': event.eventIdentifier(),
            'title': event.title(),
            'start': self._nsdate_to_datetime(event.startDate()),
            'end': self._nsdate_to_datetime(event.endDate()),
            'description': event.notes() if event.notes() else None,
            'location': event.location() if event.location() else None,
            'calendar': event.calendar().title(),
            'calendar_id': event.calendar().calendarIdentifier(),
            'all_day': event.isAllDay()
        }

    def update_event(
        self,
        event_id: str,
        title: Optional[str] = None,
        start_date: Optional[datetime] = None,
        duration_minutes: Optional[int] = None,
        description: Optional[str] = None,
        location: Optional[str] = None
    ) -> bool:
        """Update an existing event.

        Args:
            event_id: Event identifier
            title: New title (optional)
            start_date: New start date (optional)
            duration_minutes: New duration in minutes (optional)
            description: New description (optional)
            location: New location (optional)

        Returns:
            True if successful, False otherwise
        """
        event = self.store.eventWithIdentifier_(event_id)
        if not event:
            raise ValueError(f"Event with ID '{event_id}' not found")

        if title is not None:
            event.setTitle_(title)

        if start_date is not None:
            old_duration = event.endDate().timeIntervalSinceDate_(event.startDate())
            event.setStartDate_(self._datetime_to_nsdate(start_date))

            if duration_minutes is not None:
                # Use new duration
                event.setEndDate_(self._datetime_to_nsdate(
                    start_date + timedelta(minutes=duration_minutes)
                ))
            else:
                # Keep old duration
                event.setEndDate_(self._datetime_to_nsdate(
                    start_date + timedelta(seconds=old_duration)
                ))
        elif duration_minutes is not None:
            # Only duration changed, keep same start
            start = self._nsdate_to_datetime(event.startDate())
            event.setEndDate_(self._datetime_to_nsdate(
                start + timedelta(minutes=duration_minutes)
            ))

        if description is not None:
            event.setNotes_(description)

        if location is not None:
            event.setLocation_(location)

        # Save changes
        success = self.store.saveEvent_span_commit_error_(
            event,
            EventKit.EKSpanThisEvent,
            True,
            None
        )

        return success

    def delete_event(self, event_id: str) -> bool:
        """Delete an event.

        Args:
            event_id: Event identifier

        Returns:
            True if successful, False otherwise
        """
        event = self.store.eventWithIdentifier_(event_id)
        if not event:
            raise ValueError(f"Event with ID '{event_id}' not found")

        success = self.store.removeEvent_span_commit_error_(
            event,
            EventKit.EKSpanThisEvent,
            True,
            None
        )

        return success

    # Helper methods

    def _datetime_to_nsdate(self, dt: datetime):
        """Convert Python datetime to NSDate."""
        timestamp = dt.timestamp()
        return Foundation.NSDate.dateWithTimeIntervalSince1970_(timestamp)

    def _nsdate_to_datetime(self, nsdate) -> datetime:
        """Convert NSDate to Python datetime."""
        timestamp = nsdate.timeIntervalSince1970()
        return datetime.fromtimestamp(timestamp)

    def _color_to_hex(self, color) -> str:
        """Convert NSColor to hex string."""
        # This is a simplified version - full implementation would need color space conversion
        try:
            # Try to get RGB components
            rgb = color.colorUsingColorSpaceName_("NSCalibratedRGBColorSpace")
            if rgb:
                r = int(rgb.redComponent() * 255)
                g = int(rgb.greenComponent() * 255)
                b = int(rgb.blueComponent() * 255)
                return f"#{r:02x}{g:02x}{b:02x}"
        except:
            pass
        return "#000000"

    def _calendar_type_to_string(self, cal_type) -> str:
        """Convert calendar type to readable string."""
        types = {
            0: "Local",
            1: "CalDAV",
            2: "Exchange",
            3: "Subscription",
            4: "Birthday"
        }
        return types.get(cal_type, "Unknown")
