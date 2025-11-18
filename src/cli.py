"""
Command-line interface for myCal.
Handles argument parsing and command routing.
"""

import argparse
import sys
from datetime import datetime, timedelta
from typing import Optional
from .eventkit_bridge import EventKitBridge
from .date_parser import DateParser


class CalendarCLI:
    """Main CLI controller for calendar operations."""

    def __init__(self):
        """Initialize the CLI with EventKit bridge."""
        self.bridge = EventKitBridge()
        self.parser = self._create_parser()
        self.date_parser = DateParser()

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create the argument parser with all commands."""
        parser = argparse.ArgumentParser(
            prog='myCal',
            description='Manage your macOS Calendar from the command line',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  myCal create "Team Meeting" --date 2025-12-25 --time 14:00 --duration 60
  myCal create "Lunch" --date tomorrow --time 12:30
  myCal create "Weekly Sync" --date "next monday" --time 10:00 --calendar Work
  myCal list --date today
  myCal list --date 2025-12-25 --calendar Work
  myCal edit <event-id> --title "Updated Title" --time 15:00
  myCal delete <event-id>
  myCal calendars

Date formats: YYYY-MM-DD, today, tomorrow, yesterday, monday, next friday, +3, -2
Time formats: HH:MM, HH:MM AM/PM, HHMM
            """
        )

        subparsers = parser.add_subparsers(dest='command', help='Command to execute')

        # Create command
        create_parser = subparsers.add_parser('create', help='Create a new event')
        create_parser.add_argument('title', help='Event title')
        create_parser.add_argument('--date', required=True, help='Event date (YYYY-MM-DD, today, tomorrow, monday, etc.)')
        create_parser.add_argument('--time', required=True, help='Event time (HH:MM or HH:MM AM/PM)')
        create_parser.add_argument('--duration', type=int, default=60, help='Duration in minutes (default: 60)')
        create_parser.add_argument('--description', help='Event description')
        create_parser.add_argument('--location', help='Event location')
        create_parser.add_argument('--calendar', help='Calendar name or ID')

        # List command
        list_parser = subparsers.add_parser('list', help='List events')
        list_parser.add_argument('--date', help='Date or date range start (default: today)')
        list_parser.add_argument('--end', help='Date range end (default: 30 days from start)')
        list_parser.add_argument('--calendar', help='Filter by calendar name or ID')
        list_parser.add_argument('--verbose', '-v', action='store_true', help='Show detailed event information')

        # Edit command
        edit_parser = subparsers.add_parser('edit', help='Edit an existing event')
        edit_parser.add_argument('event_id', help='Event ID to edit')
        edit_parser.add_argument('--title', help='New title')
        edit_parser.add_argument('--date', help='New date')
        edit_parser.add_argument('--time', help='New time')
        edit_parser.add_argument('--duration', type=int, help='New duration in minutes')
        edit_parser.add_argument('--description', help='New description')
        edit_parser.add_argument('--location', help='New location')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete an event')
        delete_parser.add_argument('event_id', help='Event ID to delete')
        delete_parser.add_argument('--confirm', action='store_true', help='Skip confirmation prompt')

        # Show command (show single event details)
        show_parser = subparsers.add_parser('show', help='Show event details')
        show_parser.add_argument('event_id', help='Event ID to show')

        # Calendars command
        subparsers.add_parser('calendars', help='List all available calendars')

        return parser

    def run(self, args=None):
        """Run the CLI with provided arguments."""
        parsed_args = self.parser.parse_args(args)

        if not parsed_args.command:
            self.parser.print_help()
            return

        # Route to appropriate command handler
        command_handlers = {
            'create': self.create_event,
            'list': self.list_events,
            'edit': self.edit_event,
            'delete': self.delete_event,
            'show': self.show_event,
            'calendars': self.list_calendars
        }

        handler = command_handlers.get(parsed_args.command)
        if handler:
            try:
                handler(parsed_args)
            except ValueError as e:
                print(f"Error: {e}", file=sys.stderr)
                sys.exit(1)
            except Exception as e:
                print(f"Unexpected error: {e}", file=sys.stderr)
                sys.exit(1)
        else:
            print(f"Unknown command: {parsed_args.command}", file=sys.stderr)
            sys.exit(1)

    def create_event(self, args):
        """Handle event creation."""
        # Parse date and time
        try:
            start_datetime = self.date_parser.parse_datetime(args.date, args.time)
        except ValueError as e:
            print(f"Error parsing date/time: {e}", file=sys.stderr)
            sys.exit(1)

        # Resolve calendar
        calendar_id = None
        if args.calendar:
            calendar_id = self._resolve_calendar(args.calendar)
            if not calendar_id:
                print(f"Error: Calendar '{args.calendar}' not found", file=sys.stderr)
                sys.exit(1)

        # Create event
        event_id = self.bridge.create_event(
            title=args.title,
            start_date=start_datetime,
            duration_minutes=args.duration,
            description=args.description,
            calendar_id=calendar_id,
            location=args.location
        )

        print(f"Event created successfully!")
        print(f"  Title: {args.title}")
        print(f"  When: {self.date_parser.format_datetime_verbose(start_datetime)}")
        print(f"  Duration: {args.duration} minutes")
        if args.location:
            print(f"  Location: {args.location}")
        print(f"  Event ID: {event_id}")

    def list_events(self, args):
        """Handle event listing."""
        # Parse date range
        start_date = None
        end_date = None

        if args.date:
            try:
                start_date = self.date_parser.parse_date(args.date)
            except ValueError as e:
                print(f"Error parsing start date: {e}", file=sys.stderr)
                sys.exit(1)

        if args.end:
            try:
                end_date = self.date_parser.parse_date(args.end)
            except ValueError as e:
                print(f"Error parsing end date: {e}", file=sys.stderr)
                sys.exit(1)

        # Resolve calendar
        calendar_id = None
        if args.calendar:
            calendar_id = self._resolve_calendar(args.calendar)
            if not calendar_id:
                print(f"Error: Calendar '{args.calendar}' not found", file=sys.stderr)
                sys.exit(1)

        # Get events
        events = self.bridge.list_events(
            start_date=start_date,
            end_date=end_date,
            calendar_id=calendar_id
        )

        if not events:
            print("No events found.")
            return

        # Display events
        print(f"\nFound {len(events)} event(s):\n")

        for event in events:
            duration_minutes = int((event['end'] - event['start']).total_seconds() / 60)

            if args.verbose:
                print(f"ID: {event['id']}")
                print(f"Title: {event['title']}")
                print(f"When: {self.date_parser.format_datetime_verbose(event['start'])}")
                print(f"Duration: {duration_minutes} minutes")
                print(f"Calendar: {event['calendar']}")
                if event['location']:
                    print(f"Location: {event['location']}")
                if event['description']:
                    print(f"Description: {event['description']}")
                print()
            else:
                # Compact format
                time_str = self.date_parser.format_datetime(event['start'])
                title = event['title'][:50]  # Truncate long titles
                calendar = f"[{event['calendar']}]"
                print(f"{time_str:20} {title:50} {calendar:20}")
                print(f"  ID: {event['id']}")

    def edit_event(self, args):
        """Handle event editing."""
        # Check if event exists
        event = self.bridge.get_event(args.event_id)
        if not event:
            print(f"Error: Event with ID '{args.event_id}' not found", file=sys.stderr)
            sys.exit(1)

        # Parse new values
        new_start = None
        if args.date or args.time:
            # If only date or only time is provided, use current values for the other
            date_str = args.date if args.date else event['start'].strftime('%Y-%m-%d')
            time_str = args.time if args.time else event['start'].strftime('%H:%M')

            try:
                new_start = self.date_parser.parse_datetime(date_str, time_str)
            except ValueError as e:
                print(f"Error parsing date/time: {e}", file=sys.stderr)
                sys.exit(1)

        # Update event
        success = self.bridge.update_event(
            event_id=args.event_id,
            title=args.title,
            start_date=new_start,
            duration_minutes=args.duration,
            description=args.description,
            location=args.location
        )

        if success:
            print("Event updated successfully!")
            # Show updated event
            updated_event = self.bridge.get_event(args.event_id)
            if updated_event:
                print(f"  Title: {updated_event['title']}")
                print(f"  When: {self.date_parser.format_datetime_verbose(updated_event['start'])}")
                duration_minutes = int((updated_event['end'] - updated_event['start']).total_seconds() / 60)
                print(f"  Duration: {duration_minutes} minutes")
                if updated_event['location']:
                    print(f"  Location: {updated_event['location']}")
        else:
            print("Error: Failed to update event", file=sys.stderr)
            sys.exit(1)

    def delete_event(self, args):
        """Handle event deletion."""
        # Check if event exists
        event = self.bridge.get_event(args.event_id)
        if not event:
            print(f"Error: Event with ID '{args.event_id}' not found", file=sys.stderr)
            sys.exit(1)

        # Confirm deletion
        if not args.confirm:
            print(f"Are you sure you want to delete this event?")
            print(f"  Title: {event['title']}")
            print(f"  When: {self.date_parser.format_datetime_verbose(event['start'])}")
            response = input("Type 'yes' to confirm: ")
            if response.lower() != 'yes':
                print("Deletion cancelled.")
                return

        # Delete event
        success = self.bridge.delete_event(args.event_id)
        if success:
            print(f"Event '{event['title']}' deleted successfully!")
        else:
            print("Error: Failed to delete event", file=sys.stderr)
            sys.exit(1)

    def show_event(self, args):
        """Handle showing a single event's details."""
        event = self.bridge.get_event(args.event_id)
        if not event:
            print(f"Error: Event with ID '{args.event_id}' not found", file=sys.stderr)
            sys.exit(1)

        duration_minutes = int((event['end'] - event['start']).total_seconds() / 60)

        print(f"\nEvent Details:")
        print(f"  ID: {event['id']}")
        print(f"  Title: {event['title']}")
        print(f"  When: {self.date_parser.format_datetime_verbose(event['start'])}")
        print(f"  Duration: {duration_minutes} minutes")
        print(f"  Calendar: {event['calendar']}")
        if event['location']:
            print(f"  Location: {event['location']}")
        if event['description']:
            print(f"  Description: {event['description']}")
        print()

    def list_calendars(self, args):
        """Handle calendar listing."""
        calendars = self.bridge.get_calendars()
        default_id = self.bridge.get_default_calendar()

        print(f"\nAvailable Calendars ({len(calendars)}):\n")

        for cal in calendars:
            default_marker = " (default)" if cal['id'] == default_id else ""
            modifiable = "read/write" if cal['allows_modifications'] else "read-only"

            print(f"{cal['title']}{default_marker}")
            print(f"  ID: {cal['id']}")
            print(f"  Type: {cal['type']}")
            print(f"  Access: {modifiable}")
            print()

    def _resolve_calendar(self, calendar_name_or_id: str) -> Optional[str]:
        """Resolve a calendar name or ID to a calendar ID.

        Args:
            calendar_name_or_id: Calendar name or ID

        Returns:
            Calendar ID or None if not found
        """
        # First, try as ID
        cal = self.bridge.get_calendar_by_id(calendar_name_or_id)
        if cal:
            return calendar_name_or_id

        # Try as name
        cal = self.bridge.get_calendar_by_name(calendar_name_or_id)
        if cal:
            return cal.calendarIdentifier()

        return None


def main():
    """Main entry point for the CLI."""
    cli = CalendarCLI()
    cli.run()


if __name__ == '__main__':
    main()
