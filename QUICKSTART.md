# myCal Quick Start Guide

Get started with myCal in 5 minutes!

## Installation

```bash
# 1. Navigate to the myCal directory
cd /Users/cleytontioyama/Code/myCal

# 2. Install dependencies (if not already installed)
pip3 install -r requirements.txt

# 3. Make the script executable
chmod +x myCal

# 4. Add to PATH (choose one method)

# Option A: Symlink to /usr/local/bin
sudo ln -s /Users/cleytontioyama/Code/myCal/myCal /usr/local/bin/myCal

# Option B: Add to your shell profile
echo 'export PATH="/Users/cleytontioyama/Code/myCal:$PATH"' >> ~/.zshrc
source ~/.zshrc

# 5. Test installation
myCal --help
```

## First Steps

### 1. Grant Calendar Access

When you run myCal for the first time, macOS will prompt you to grant Calendar access. Click "OK".

If you accidentally denied it:
- Go to **System Settings > Privacy & Security > Calendar**
- Enable access for your terminal app

### 2. View Your Calendars

```bash
myCal calendars
```

This shows all available calendars and their IDs.

### 3. Create Your First Event

```bash
# Simple event
myCal create "Coffee Break" --date tomorrow --time 10:30 --duration 15

# More detailed event
myCal create "Team Meeting" --date "next monday" --time 14:00 \
  --duration 60 --location "Conference Room" \
  --description "Weekly team sync"
```

### 4. View Events

```bash
# Today's events
myCal list --date today

# This week's events
myCal list --date today --end +7

# Specific calendar
myCal list --calendar "Work" --date today
```

### 5. Edit an Event

```bash
# First, list events to get the ID
myCal list --date tomorrow

# Then edit using the ID
myCal edit <event-id> --title "Updated Title" --time 15:00
```

### 6. Delete an Event

```bash
# With confirmation
myCal delete <event-id>

# Skip confirmation
myCal delete <event-id> --confirm
```

## Common Use Cases

### Daily Workflow

```bash
# Check what's on your plate
myCal list --date today

# Add a quick meeting
myCal create "Quick Sync" --date today --time 16:00 --duration 30

# See the week ahead
myCal list --date today --end +7
```

### Working with Specific Calendars

```bash
# Work events only
myCal list --calendar "Work" --date today --end +7

# Personal events
myCal list --calendar "Personal" --date tomorrow

# Add to specific calendar
myCal create "Gym" --date tomorrow --time 18:00 \
  --calendar "Personal"
```

### Flexible Date Entry

```bash
# Absolute date
myCal create "Meeting" --date 2025-12-25 --time 14:00

# Relative dates
myCal create "Lunch" --date tomorrow --time 12:30
myCal create "Meeting" --date "next monday" --time 10:00
myCal create "Review" --date +3 --time 15:00  # 3 days from now

# Day of week
myCal create "Standup" --date friday --time 9:00
```

## Tips & Tricks

### 1. Event IDs

Event IDs are long strings like `47CF6ACC-A3A9-4AC4-9591-B3F2BC1DFBA9:E99E19DB-11EC-462F-AE2A-F3D05619FAD8`

To make editing easier:
```bash
# List and copy the ID
myCal list --date tomorrow

# Use command history or copy-paste the ID
myCal edit <paste-id-here> --title "New Title"
```

### 2. Time Formats

All these work:
- `14:00` (24-hour)
- `2:00 PM` (12-hour)
- `2 PM` (short)
- `1400` (compact)

### 3. Default Duration

If you don't specify `--duration`, events default to 60 minutes.

### 4. Calendar Names

Calendar names are case-insensitive:
```bash
myCal list --calendar "work"    # Works
myCal list --calendar "Work"    # Also works
```

### 5. Scripting

Create multiple events at once:
```bash
#!/bin/bash
# Add standup for the week
for day in monday tuesday wednesday thursday friday; do
  myCal create "Daily Standup" --date "next $day" \
    --time 9:00 --duration 15 --calendar "Work"
done
```

## Troubleshooting

### "Calendar access denied"

**Fix**: Grant access in System Settings > Privacy & Security > Calendar

### "Event not found"

**Fix**: Event IDs can change. Use `myCal list` to get the current ID.

### "Calendar 'X' not found"

**Fix**: Run `myCal calendars` to see exact names (case-sensitive for IDs).

### "PyObjC not installed"

**Fix**:
```bash
pip3 install pyobjc-core pyobjc-framework-EventKit pyobjc-framework-Cocoa
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Try different date formats
- Explore the `--verbose` flag with `list`
- Set up shell aliases for common commands

## Shell Aliases (Optional)

Add these to your `~/.zshrc` or `~/.bash_profile`:

```bash
alias cal-today='myCal list --date today'
alias cal-week='myCal list --date today --end +7'
alias cal-add='myCal create'
alias cal-list='myCal list'
```

Then use them:
```bash
cal-today
cal-week
cal-add "Meeting" --date tomorrow --time 14:00
```

## Support

For help: `myCal --help` or `myCal create --help`

For issues: Check README.md or open an issue on GitHub
