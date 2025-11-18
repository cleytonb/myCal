#!/bin/bash
# myCal Demo Script
# Demonstrates all major features of myCal

set -e

MYCAL="python3 myCal"
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

clear

echo "╔════════════════════════════════════════════════════════╗"
echo "║                   myCal Demo                           ║"
echo "║     Command-Line Calendar for macOS                    ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

pause() {
    echo ""
    echo -e "${YELLOW}Press Enter to continue...${NC}"
    read
    echo ""
}

demo() {
    echo -e "${BLUE}▶ $1${NC}"
    echo -e "${GREEN}$ $2${NC}"
    echo ""
}

# Introduction
echo "This demo will showcase all major features of myCal."
echo "We'll create, list, edit, and delete calendar events."
pause

# 1. Show help
demo "1. Display help information" "$MYCAL --help"
$MYCAL --help
pause

# 2. List calendars
demo "2. List all available calendars" "$MYCAL calendars"
$MYCAL calendars
pause

# 3. Create event with absolute date
demo "3. Create event with absolute date" \
     "$MYCAL create \"Team Meeting\" --date 2025-12-25 --time 14:00 --duration 60"
EVENT1_OUTPUT=$($MYCAL create "Team Meeting" --date 2025-12-25 --time 14:00 --duration 60 2>&1)
echo "$EVENT1_OUTPUT"
EVENT1_ID=$(echo "$EVENT1_OUTPUT" | grep "Event ID:" | awk '{print $3}')
pause

# 4. Create event with relative date
demo "4. Create event with relative date (tomorrow)" \
     "$MYCAL create \"Lunch Break\" --date tomorrow --time 12:30 --duration 60"
EVENT2_OUTPUT=$($MYCAL create "Lunch Break" --date tomorrow --time 12:30 --duration 60 2>&1)
echo "$EVENT2_OUTPUT"
EVENT2_ID=$(echo "$EVENT2_OUTPUT" | grep "Event ID:" | awk '{print $3}')
pause

# 5. Create event with date math
demo "5. Create event using date arithmetic (+3 days)" \
     "$MYCAL create \"Project Review\" --date +3 --time 10:00 --duration 90"
EVENT3_OUTPUT=$($MYCAL create "Project Review" --date +3 --time 10:00 --duration 90 2>&1)
echo "$EVENT3_OUTPUT"
EVENT3_ID=$(echo "$EVENT3_OUTPUT" | grep "Event ID:" | awk '{print $3}')
pause

# 6. Create event with full details
demo "6. Create event with all details (location, description)" \
     "$MYCAL create \"Client Meeting\" --date +5 --time 15:00 --duration 120 --location \"Conference Room A\" --description \"Quarterly business review\""
EVENT4_OUTPUT=$($MYCAL create "Client Meeting" --date +5 --time 15:00 --duration 120 --location "Conference Room A" --description "Quarterly business review" 2>&1)
echo "$EVENT4_OUTPUT"
EVENT4_ID=$(echo "$EVENT4_OUTPUT" | grep "Event ID:" | awk '{print $3}')
pause

# 7. List today's events
demo "7. List today's events" "$MYCAL list --date today"
$MYCAL list --date today
pause

# 8. List tomorrow's events
demo "8. List tomorrow's events" "$MYCAL list --date tomorrow"
$MYCAL list --date tomorrow
pause

# 9. List events with date range
demo "9. List all events for next 7 days" "$MYCAL list --date today --end +7"
$MYCAL list --date today --end +7
pause

# 10. Show event details
if [ -n "$EVENT2_ID" ]; then
    demo "10. Show detailed event information" "$MYCAL show <event-id>"
    $MYCAL show "$EVENT2_ID"
    pause
fi

# 11. Edit event title
if [ -n "$EVENT2_ID" ]; then
    demo "11. Edit event - change title" "$MYCAL edit <event-id> --title \"Team Lunch\""
    $MYCAL edit "$EVENT2_ID" --title "Team Lunch"
    pause
fi

# 12. Edit event time
if [ -n "$EVENT2_ID" ]; then
    demo "12. Edit event - change time" "$MYCAL edit <event-id> --time 13:00"
    $MYCAL edit "$EVENT2_ID" --time 13:00
    pause
fi

# 13. Verify the edit
if [ -n "$EVENT2_ID" ]; then
    demo "13. Verify the changes" "$MYCAL show <event-id>"
    $MYCAL show "$EVENT2_ID"
    pause
fi

# 14. Open Calendar.app to verify sync
demo "14. Open Calendar.app to verify synchronization" "open -a Calendar"
echo "Opening Calendar.app..."
echo "You should see all the events we just created!"
open -a Calendar
pause

# Cleanup
echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║                   Cleanup                              ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""
echo "We'll now delete all demo events to clean up."
pause

# Delete events
for EVENT_ID in "$EVENT1_ID" "$EVENT2_ID" "$EVENT3_ID" "$EVENT4_ID"; do
    if [ -n "$EVENT_ID" ]; then
        echo "Deleting event $EVENT_ID..."
        $MYCAL delete "$EVENT_ID" --confirm 2>&1 || true
    fi
done

echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║                Demo Complete!                          ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""
echo "Key features demonstrated:"
echo "  ✓ Creating events with various date formats"
echo "  ✓ Adding event details (location, description)"
echo "  ✓ Listing events by date range"
echo "  ✓ Showing detailed event information"
echo "  ✓ Editing events (title, time)"
echo "  ✓ Deleting events"
echo "  ✓ Instant Calendar.app synchronization"
echo ""
echo "Next steps:"
echo "  • Read QUICKSTART.md for basic usage"
echo "  • Check EXAMPLES.md for more examples"
echo "  • Run: myCal --help for command reference"
echo "  • Start managing your calendar from the terminal!"
echo ""
