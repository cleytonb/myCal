# 🎯 START HERE - myCal Quick Reference

Welcome to **myCal** - Your command-line calendar manager for macOS!

## ⚡ Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Make Executable
```bash
chmod +x myCal
```

### 3. Run Your First Command
```bash
./myCal calendars
```

When prompted, **grant Calendar access** in the macOS popup.

## 🚀 Add to PATH (Optional but Recommended)

Choose one method:

**Option A: Symlink (Recommended)**
```bash
sudo ln -s $(pwd)/myCal /usr/local/bin/myCal
```

**Option B: Add to Shell Profile**
```bash
echo "export PATH=\"$(pwd):\$PATH\"" >> ~/.zshrc
source ~/.zshrc
```

After this, use `myCal` from anywhere!

## 📖 Essential Commands

```bash
# List your calendars
myCal calendars

# Create an event
myCal create "Team Meeting" --date tomorrow --time 14:00

# List today's events
myCal list --date today

# List this week
myCal list --date today --end +7

# Get help
myCal --help
```

## 📚 Documentation Guide

| File | Purpose | When to Read |
|------|---------|--------------|
| **README.md** | Complete documentation | Reference guide |
| **QUICKSTART.md** | 5-minute tutorial | First-time users |
| **INSTALL.md** | Detailed installation | Setup issues |
| **EXAMPLES.md** | Real-world usage | Learn by example |
| **FEATURES.md** | Feature checklist | See what's possible |
| **PROJECT_SUMMARY.md** | Technical overview | Developers |

## 🎬 Try the Demo

```bash
./demo.sh
```

Interactive demonstration of all features!

## 💡 Common Tasks

### Create Events
```bash
# Simple event
myCal create "Lunch" --date tomorrow --time 12:30

# With details
myCal create "Client Meeting" \
  --date "next monday" --time 14:00 --duration 90 \
  --location "Conference Room" \
  --description "Q4 review"
```

### List Events
```bash
# Today
myCal list --date today

# Specific date
myCal list --date 2025-12-25

# Date range
myCal list --date today --end +7

# Specific calendar
myCal list --calendar "Work" --date today
```

### Edit Events
```bash
# First, get the event ID
myCal list --date tomorrow

# Then edit
myCal edit <event-id> --title "New Title"
myCal edit <event-id> --time 15:00
myCal edit <event-id> --date "next friday"
```

### Delete Events
```bash
# With confirmation
myCal delete <event-id>

# Skip confirmation
myCal delete <event-id> --confirm
```

## 🔧 Troubleshooting

### "Calendar access denied"
→ Go to **System Settings > Privacy & Security > Calendar**
→ Enable your terminal app

### "Command not found"
→ Use `./myCal` instead of `myCal`
→ Or add to PATH (see above)

### "No module named EventKit"
→ Run: `pip3 install -r requirements.txt`

### Events not in Calendar.app
→ Open Calendar.app
→ Check the correct calendar is selected
→ Wait a few seconds for iCloud sync

## ✅ Verification Checklist

After installation, verify:

- [ ] `myCal --help` works
- [ ] `myCal calendars` shows your calendars
- [ ] Create a test event: `myCal create "Test" --date tomorrow --time 14:00`
- [ ] List shows the event: `myCal list --date tomorrow`
- [ ] Event appears in Calendar.app
- [ ] Delete works: `myCal delete <event-id> --confirm`

## 🎓 Next Steps

1. ✅ Run the demo: `./demo.sh`
2. ✅ Read **QUICKSTART.md** for guided tutorial
3. ✅ Browse **EXAMPLES.md** for real-world usage
4. ✅ Set up shell aliases for faster access
5. ✅ Start managing your calendar from the terminal!

## 🔗 Quick Links

- **Full Documentation**: [README.md](README.md)
- **Quick Tutorial**: [QUICKSTART.md](QUICKSTART.md)
- **Installation Help**: [INSTALL.md](INSTALL.md)
- **Usage Examples**: [EXAMPLES.md](EXAMPLES.md)
- **Feature List**: [FEATURES.md](FEATURES.md)

## 🆘 Need Help?

1. Check the docs above
2. Run `myCal <command> --help`
3. Review troubleshooting sections
4. Check the examples

## 🎉 You're Ready!

myCal is **production-ready** and fully functional.

**All CRUD operations work**:
- ✅ Create events
- ✅ Read/List events
- ✅ Update/Edit events
- ✅ Delete events

**Instant sync** with Calendar.app - no manual refresh needed!

---

**Happy calendaring from the command line!** 📅✨
