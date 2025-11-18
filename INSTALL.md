# myCal Installation Guide

Complete installation and setup instructions for macOS.

## Prerequisites

- **macOS**: 10.14 (Mojave) or later
- **Python**: 3.8 or later (check with `python3 --version`)
- **Calendar.app**: Must be present on your system
- **Xcode Command Line Tools**: Usually pre-installed on modern macOS

## Installation Methods

### Method 1: Direct Installation (Recommended)

This method runs myCal directly from the source directory.

```bash
# 1. Navigate to the myCal directory
cd /Users/cleytontioyama/Code/myCal

# 2. Install Python dependencies
pip3 install -r requirements.txt

# 3. Make the script executable
chmod +x myCal

# 4. Test that it works
./myCal --help

# 5. Add to PATH (choose one option below)
```

#### Option A: Symlink to /usr/local/bin (Recommended)

```bash
sudo ln -s /Users/cleytontioyama/Code/myCal/myCal /usr/local/bin/myCal

# Test it
myCal --help
```

#### Option B: Add to PATH in shell profile

For **zsh** (default on macOS Catalina+):
```bash
echo 'export PATH="/Users/cleytontioyama/Code/myCal:$PATH"' >> ~/.zshrc
source ~/.zshrc

# Test it
myCal --help
```

For **bash**:
```bash
echo 'export PATH="/Users/cleytontioyama/Code/myCal:$PATH"' >> ~/.bash_profile
source ~/.bash_profile

# Test it
myCal --help
```

### Method 2: Install as Python Package

Install myCal as a Python package that can be run from anywhere.

```bash
# 1. Navigate to the myCal directory
cd /Users/cleytontioyama/Code/myCal

# 2. Install in development mode
pip3 install -e .

# 3. Test it
myCal --help
```

### Method 3: Manual Installation (No PATH modification)

Use myCal without adding to PATH.

```bash
# 1. Install dependencies
cd /Users/cleytontioyama/Code/myCal
pip3 install -r requirements.txt

# 2. Run directly
python3 /Users/cleytontioyama/Code/myCal/myCal --help

# Optional: Create an alias
echo 'alias myCal="python3 /Users/cleytontioyama/Code/myCal/myCal"' >> ~/.zshrc
source ~/.zshrc
```

## Dependency Installation

### Install PyObjC Manually

If the requirements.txt installation fails, install PyObjC packages individually:

```bash
# Core PyObjC
pip3 install pyobjc-core

# EventKit framework
pip3 install pyobjc-framework-EventKit

# Cocoa framework
pip3 install pyobjc-framework-Cocoa

# Verify installation
python3 -c "import EventKit; print('EventKit available')"
```

### Using Virtual Environment (Optional)

For a clean, isolated installation:

```bash
# 1. Create virtual environment
cd /Users/cleytontioyama/Code/myCal
python3 -m venv venv

# 2. Activate it
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run myCal
python myCal --help

# To deactivate later
deactivate
```

## First Run Setup

### Grant Calendar Access

1. Run any myCal command:
   ```bash
   myCal calendars
   ```

2. macOS will prompt: **"myCal would like to access your calendar"**

3. Click **"OK"** to grant access

4. The command will execute and show your calendars

### If You Denied Access

If you accidentally clicked "Don't Allow":

1. Open **System Settings** (or **System Preferences**)
2. Go to **Privacy & Security** → **Calendar**
3. Find your terminal app in the list:
   - **Terminal** (if using Terminal.app)
   - **iTerm** (if using iTerm2)
   - Your terminal emulator name
4. Check the box next to it to enable access
5. Restart your terminal
6. Try the command again

### Verify Installation

```bash
# 1. Check help works
myCal --help

# 2. List available calendars
myCal calendars

# 3. Create a test event
myCal create "Installation Test" --date tomorrow --time 14:00

# 4. Verify it appears
myCal list --date tomorrow

# 5. Delete the test event
myCal list --date tomorrow  # Get the event ID
myCal delete <event-id> --confirm

# 6. Open Calendar.app to verify integration
open -a Calendar
```

## Troubleshooting

### "Command not found: myCal"

**Cause**: myCal is not in your PATH

**Solution 1**: Use full path
```bash
python3 /Users/cleytontioyama/Code/myCal/myCal --help
```

**Solution 2**: Add to PATH (see Method 1, step 5 above)

**Solution 3**: Create alias
```bash
alias myCal="python3 /Users/cleytontioyama/Code/myCal/myCal"
```

### "No module named 'EventKit'"

**Cause**: PyObjC not installed

**Solution**:
```bash
pip3 install pyobjc-core pyobjc-framework-EventKit pyobjc-framework-Cocoa
```

### "Calendar access denied"

**Cause**: Calendar permission not granted

**Solution**:
1. System Settings → Privacy & Security → Calendar
2. Enable your terminal app
3. Restart terminal

### "Permission denied" when running myCal

**Cause**: Script not executable

**Solution**:
```bash
chmod +x /Users/cleytontioyama/Code/myCal/myCal
```

### Events not appearing in Calendar.app

**Cause**: Usually Calendar.app needs a refresh

**Solution**:
1. Quit and reopen Calendar.app
2. Wait a few seconds (iCloud sync)
3. Check the correct calendar is visible in Calendar.app
4. Run `myCal calendars` to verify which calendar was used

### "Bad interpreter" or shebang errors

**Cause**: Python path incorrect

**Solution**: Edit the first line of `myCal` file
```bash
#!/usr/bin/env python3
```

Or run directly:
```bash
python3 myCal --help
```

### Conflicts with existing `cal` command

The built-in macOS `cal` command shows a calendar. Our tool is `myCal` (capital C).

If you created an alias `cal`, it may conflict:
```bash
# Use full name
myCal list --date today

# Or use different alias
alias mycalendar="myCal"
```

## Uninstallation

### Remove Symlink

If you used Method 1, Option A:
```bash
sudo rm /usr/local/bin/myCal
```

### Remove from PATH

If you used Method 1, Option B:
```bash
# Edit your shell profile
nano ~/.zshrc  # or ~/.bash_profile

# Remove the line:
# export PATH="/Users/cleytontioyama/Code/myCal:$PATH"

# Save and reload
source ~/.zshrc
```

### Uninstall Python Package

If you used Method 2:
```bash
pip3 uninstall mycal-cli
```

### Remove Dependencies

If you want to remove PyObjC (be careful - other apps may use it):
```bash
pip3 uninstall pyobjc-core pyobjc-framework-EventKit pyobjc-framework-Cocoa
```

### Remove Source Files

```bash
rm -rf /Users/cleytontioyama/Code/myCal
```

### Revoke Calendar Access

1. System Settings → Privacy & Security → Calendar
2. Uncheck your terminal app

## Upgrading

If you update the myCal source code:

```bash
# Navigate to directory
cd /Users/cleytontioyama/Code/myCal

# Pull latest changes (if using git)
git pull

# Reinstall dependencies (if changed)
pip3 install -r requirements.txt

# No other action needed - scripts update automatically
```

## Platform-Specific Notes

### macOS Sonoma (14.x) and Later

Calendar permissions are more strict. Make sure:
- Full Disk Access may be required for some terminals
- System Settings → Privacy & Security → Full Disk Access
- Add your terminal app if Calendar access isn't working

### macOS Ventura (13.x)

Works out of the box with standard Calendar permissions.

### macOS Monterey (12.x) and earlier

May need Xcode Command Line Tools:
```bash
xcode-select --install
```

## Advanced Installation

### System-Wide Installation

To make myCal available for all users:

```bash
# Install dependencies system-wide
sudo pip3 install -r requirements.txt

# Copy to system location
sudo cp myCal /usr/local/bin/
sudo chmod +x /usr/local/bin/myCal

# Copy source files
sudo mkdir -p /usr/local/lib/mycal
sudo cp -r src /usr/local/lib/mycal/

# Update myCal shebang to reference correct location
sudo sed -i '' 's|sys.path.insert.*|sys.path.insert(0, "/usr/local/lib/mycal")|' /usr/local/bin/myCal
```

### Homebrew Formula (Future)

We plan to create a Homebrew formula for easier installation:

```bash
# Future installation method
brew tap yourusername/mycal
brew install mycal
```

## Verification Checklist

After installation, verify everything works:

- [ ] `myCal --help` shows help text
- [ ] `myCal calendars` lists your calendars
- [ ] `myCal create "Test" --date tomorrow --time 14:00` creates an event
- [ ] `myCal list --date tomorrow` shows the test event
- [ ] The event appears in Calendar.app
- [ ] `myCal delete <event-id> --confirm` removes the event
- [ ] The event disappears from Calendar.app

## Getting Help

If you encounter issues:

1. Check this troubleshooting guide
2. Review the [README.md](README.md)
3. Check [QUICKSTART.md](QUICKSTART.md)
4. Review [EXAMPLES.md](EXAMPLES.md) for usage patterns
5. Open an issue on GitHub with:
   - Your macOS version
   - Python version (`python3 --version`)
   - Error message
   - Steps to reproduce

## Next Steps

Once installed:

1. Read [QUICKSTART.md](QUICKSTART.md) for basic usage
2. Review [EXAMPLES.md](EXAMPLES.md) for real-world examples
3. Set up shell aliases for common operations
4. Integrate with your workflow
5. Consider automating recurring events with scripts

Enjoy using myCal!
