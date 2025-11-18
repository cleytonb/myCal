# myCal Usage Examples

Real-world examples of using myCal for calendar management.

## Basic Event Management

### Creating Events

```bash
# Simple event with minimal details
myCal create "Lunch" --date tomorrow --time 12:30

# Event with all details
myCal create "Client Presentation" \
  --date 2025-12-15 \
  --time 14:00 \
  --duration 90 \
  --location "Conference Room B" \
  --description "Q4 review presentation for key stakeholders" \
  --calendar "Work"

# Quick 30-minute event today
myCal create "Coffee Break" --date today --time 15:00 --duration 30

# All-day event (use large duration)
myCal create "Conference" --date 2025-12-20 --time 09:00 --duration 480
```

### Listing Events

```bash
# Today's schedule
myCal list --date today

# This week's events
myCal list --date today --end +7

# Next week's events
myCal list --date +7 --end +14

# All December events
myCal list --date 2025-12-01 --end 2025-12-31

# Work calendar only
myCal list --calendar "Work" --date today --end +30

# Verbose output with full details
myCal list --date tomorrow --verbose
```

### Editing Events

```bash
# First, find the event
myCal list --date tomorrow

# Change the title
myCal edit <event-id> --title "Updated Meeting Title"

# Reschedule to different time
myCal edit <event-id> --time 16:00

# Reschedule to different day
myCal edit <event-id> --date "next monday"

# Change both date and time
myCal edit <event-id> --date 2025-12-20 --time 10:00

# Extend duration
myCal edit <event-id> --duration 120

# Update location
myCal edit <event-id> --location "Virtual - Zoom"

# Update multiple fields at once
myCal edit <event-id> \
  --title "Rescheduled Meeting" \
  --date "next friday" \
  --time 14:30 \
  --duration 60
```

### Deleting Events

```bash
# Delete with confirmation prompt
myCal delete <event-id>
# (You'll be asked to type 'yes' to confirm)

# Delete without confirmation (be careful!)
myCal delete <event-id> --confirm
```

## Date Format Examples

### Absolute Dates

```bash
# ISO format (YYYY-MM-DD) - recommended
myCal create "New Year Party" --date 2025-12-31 --time 20:00

# US format (MM/DD/YYYY)
myCal create "Independence Day" --date 12/25/2025 --time 12:00

# Alternative format
myCal create "Event" --date 2025/12/25 --time 14:00
```

### Relative Dates

```bash
# Today, tomorrow, yesterday
myCal create "Today's Meeting" --date today --time 15:00
myCal create "Tomorrow's Task" --date tomorrow --time 09:00
myCal create "Missed Yesterday" --date yesterday --time 14:00

# Days from now (positive or negative)
myCal create "In 3 Days" --date +3 --time 10:00
myCal create "5 Days Ago" --date -5 --time 14:00
myCal create "Next Week" --date +7 --time 09:00
```

### Weekday References

```bash
# Next occurrence of a weekday
myCal create "Monday Meeting" --date monday --time 10:00
myCal create "Friday Review" --date friday --time 16:00

# Explicitly next week
myCal create "Next Week Monday" --date "next monday" --time 09:00
myCal create "Next Wednesday" --date "next wednesday" --time 14:00

# This week (if the day hasn't passed)
myCal create "This Friday" --date "this friday" --time 17:00
```

## Time Format Examples

```bash
# 24-hour format
myCal create "Morning Meeting" --date tomorrow --time 09:00
myCal create "Afternoon Session" --date tomorrow --time 14:30

# 12-hour format with AM/PM
myCal create "Breakfast" --date tomorrow --time "9:00 AM"
myCal create "Dinner" --date tomorrow --time "7:30 PM"

# Short format
myCal create "Lunch" --date tomorrow --time "12 PM"
myCal create "Early Meeting" --date tomorrow --time "9 AM"

# Compact format (no colon)
myCal create "Event" --date tomorrow --time 1430
```

## Working with Multiple Calendars

```bash
# List all available calendars
myCal calendars

# Create events in specific calendars
myCal create "Sprint Planning" --date "next monday" --time 09:00 --calendar "Work"
myCal create "Dentist Appointment" --date tomorrow --time 14:00 --calendar "Personal"
myCal create "Team Lunch" --date friday --time 12:00 --calendar "Work"

# View events from specific calendar
myCal list --calendar "Work" --date today --end +7
myCal list --calendar "Personal" --date today --end +30

# View all calendars combined (default)
myCal list --date today --end +7
```

## Real-World Workflows

### Daily Planning

```bash
#!/bin/bash
# Check morning schedule

echo "=== Today's Schedule ==="
myCal list --date today

echo ""
echo "=== Tomorrow's Schedule ==="
myCal list --date tomorrow
```

### Weekly Review

```bash
#!/bin/bash
# Weekly planning script

echo "=== This Week ==="
myCal list --date today --end +7

echo ""
echo "=== Next Week ==="
myCal list --date +7 --end +14
```

### Create Recurring Daily Standups

```bash
#!/bin/bash
# Create daily standups for next week

for day in monday tuesday wednesday thursday friday; do
  myCal create "Daily Standup" \
    --date "next $day" \
    --time 09:00 \
    --duration 15 \
    --calendar "Work" \
    --description "Team sync-up"
  echo "Created standup for $day"
done
```

### Create Multiple Meetings

```bash
#!/bin/bash
# Schedule multiple 1-on-1s

declare -a team=("Alice" "Bob" "Charlie" "Diana")
time="10:00"

for person in "${team[@]}"; do
  myCal create "1-on-1 with $person" \
    --date "next monday" \
    --time "$time" \
    --duration 30 \
    --calendar "Work"
  echo "Scheduled 1-on-1 with $person at $time"

  # Increment time by 30 minutes for next meeting
  time=$(date -j -v+30M -f "%H:%M" "$time" "+%H:%M")
done
```

### Block Focus Time

```bash
#!/bin/bash
# Block focus time every day this week

for i in {0..4}; do
  date="+$i"
  myCal create "Focus Time - No Meetings" \
    --date "$date" \
    --time 09:00 \
    --duration 120 \
    --calendar "Work" \
    --description "Deep work block"
done
```

### Meeting Prep Reminders

```bash
#!/bin/bash
# Create a meeting with prep time

# Main meeting
myCal create "Board Meeting" \
  --date "next monday" \
  --time 14:00 \
  --duration 120 \
  --location "Executive Board Room" \
  --calendar "Work"

# Prep time (30 min before)
myCal create "Board Meeting Prep" \
  --date "next monday" \
  --time 13:30 \
  --duration 30 \
  --calendar "Work" \
  --description "Review slides and agenda"
```

### Personal Schedule Management

```bash
# Morning routine
myCal create "Gym" --date tomorrow --time 06:30 --duration 60 --calendar "Personal"
myCal create "Breakfast" --date tomorrow --time 08:00 --duration 30 --calendar "Personal"

# Appointments
myCal create "Doctor Appointment" \
  --date "next tuesday" \
  --time 15:00 \
  --duration 45 \
  --location "Main Street Clinic" \
  --calendar "Personal"

# Social events
myCal create "Dinner with Friends" \
  --date friday \
  --time 19:00 \
  --duration 120 \
  --location "Italian Restaurant" \
  --calendar "Personal"
```

### Travel Planning

```bash
#!/bin/bash
# Block out travel days

# Flight there
myCal create "Flight to NYC" \
  --date 2025-12-15 \
  --time 08:00 \
  --duration 300 \
  --description "Flight AA123" \
  --calendar "Personal"

# Conference days
for day in {15..17}; do
  myCal create "Tech Conference" \
    --date "2025-12-$day" \
    --time 09:00 \
    --duration 480 \
    --location "NYC Convention Center" \
    --calendar "Work"
done

# Flight back
myCal create "Flight Home" \
  --date 2025-12-17 \
  --time 18:00 \
  --duration 300 \
  --description "Flight AA456" \
  --calendar "Personal"
```

## Advanced Scripting

### Find Free Slots

```bash
#!/bin/bash
# List today's events to find free time

echo "Today's busy times:"
myCal list --date today --calendar "Work" | grep -v "^$"
echo ""
echo "Check for gaps and schedule accordingly"
```

### Backup Event List

```bash
#!/bin/bash
# Export this month's events to a text file

month=$(date +%Y-%m)
start="${month}-01"
end="${month}-31"

myCal list --date "$start" --end "$end" --verbose > "events_${month}.txt"
echo "Events backed up to events_${month}.txt"
```

### Calendar Summary

```bash
#!/bin/bash
# Summary of upcoming events

echo "=== CALENDAR SUMMARY ==="
echo ""
echo "Available calendars:"
myCal calendars | grep "^[A-Z]" | wc -l | xargs echo "Total:"

echo ""
echo "Events today:"
myCal list --date today | grep "^2025" | wc -l

echo ""
echo "Events this week:"
myCal list --date today --end +7 | grep "^2025" | wc -l

echo ""
echo "Events next 30 days:"
myCal list --date today --end +30 | grep "^2025" | wc -l
```

### Interactive Event Creation

```bash
#!/bin/bash
# Interactive event creator

echo "=== Quick Event Creator ==="
read -p "Event title: " title
read -p "Date (today/tomorrow/YYYY-MM-DD): " date
read -p "Time (HH:MM): " time
read -p "Duration in minutes (default 60): " duration
duration=${duration:-60}
read -p "Calendar (press enter for default): " calendar

if [ -z "$calendar" ]; then
  myCal create "$title" --date "$date" --time "$time" --duration "$duration"
else
  myCal create "$title" --date "$date" --time "$time" --duration "$duration" --calendar "$calendar"
fi
```

### Today's Briefing

```bash
#!/bin/bash
# Morning briefing of today's schedule

clear
echo "╔════════════════════════════════════════╗"
echo "║       TODAY'S SCHEDULE                 ║"
echo "╚════════════════════════════════════════╝"
echo ""

myCal list --date today --verbose

echo ""
echo "Have a productive day!"
```

## Integration Examples

### With Terminal Notifications

```bash
#!/bin/bash
# Create event and notify

EVENT_OUTPUT=$(myCal create "Important Meeting" --date tomorrow --time 14:00 2>&1)

if echo "$EVENT_OUTPUT" | grep -q "Event created successfully"; then
  osascript -e 'display notification "Event created successfully" with title "myCal"'
else
  osascript -e 'display notification "Failed to create event" with title "myCal"'
fi
```

### With Shell Aliases

Add to `~/.zshrc` or `~/.bash_profile`:

```bash
# Quick calendar checks
alias cal-today='myCal list --date today'
alias cal-tomorrow='myCal list --date tomorrow'
alias cal-week='myCal list --date today --end +7'
alias cal-month='myCal list --date today --end +30'

# Quick event creation
alias cal-add='myCal create'
alias cal-work='myCal list --calendar "Work"'
alias cal-personal='myCal list --calendar "Personal"'

# Calendar management
alias cal-list='myCal list'
alias cal-cals='myCal calendars'
```

Then use:
```bash
cal-today
cal-week
cal-add "Meeting" --date tomorrow --time 14:00
```

### With Fish Shell Functions

Add to `~/.config/fish/functions/`:

```fish
# cal-today.fish
function cal-today
    myCal list --date today $argv
end

# cal-add.fish
function cal-add
    myCal create $argv
end
```

## Tips and Best Practices

1. **Always check your calendar first**: `myCal list --date today` before creating new events
2. **Use descriptive titles**: Makes finding and managing events easier
3. **Add locations for in-person meetings**: Helps with planning your day
4. **Use different calendars for different contexts**: Work, Personal, Family, etc.
5. **Block focus time**: Schedule uninterrupted work blocks
6. **Set realistic durations**: Include buffer time between meetings
7. **Keep event IDs**: If you need to edit an event, save its ID
8. **Use scripts for recurring tasks**: Automate weekly/monthly event creation

## Troubleshooting Examples

### Find and Delete Old Events

```bash
# List old events
myCal list --date -30 --end today

# Delete specific old event
myCal delete <event-id> --confirm
```

### Verify Event Creation

```bash
# Create and immediately verify
myCal create "Test" --date tomorrow --time 14:00
myCal list --date tomorrow | grep "Test"
```

### Check Calendar Permissions

```bash
# List calendars to verify access
myCal calendars

# If you see "Access: read-only", you can't create events in that calendar
```
