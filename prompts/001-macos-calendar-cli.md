<objective>
Build a command-line application that allows users to manage calendar events directly in macOS Calendar/iCloud using simple CRUD operations. Events created, edited, or deleted via the CLI should automatically appear/update/disappear in the native macOS Calendar application without requiring AppleScript or manual intervention.

This CLI should provide a seamless experience where the terminal becomes a fast, scriptable interface to the user's calendar system.
</objective>

<context>
You are building a macOS-native calendar management tool. The target user is someone who prefers terminal interfaces and wants to manage their calendar without leaving the command line.

Tech stack option: Python, Go, or Rust (your choice based on what provides the cleanest integration with EventKit)

The key technical requirement: Use Apple's EventKit framework to write events directly to the macOS Calendar database. This ensures events appear in Calendar.app without any workarounds.

Recommended language: **Python** (easiest via PyObjC bridge to EventKit) or **Rust** (using objc crate for EventKit)
</context>

<requirements>
1. **Command-based interface** supporting:
   - `myCal create "Event Title" --date YYYY-MM-DD --time HH:MM --duration MINUTES`
   - `myCal list [--date YYYY-MM-DD] [--calendar CALENDAR_NAME]`
   - `myCal edit EVENT_ID --title "New Title" [--date ...] [--time ...]`
   - `myCal delete EVENT_ID [--confirm]`
   - `myCal calendars` (list available calendars)

2. **Integration with macOS Calendar via EventKit**:
   - Write events directly to the default calendar (or specified calendar)
   - Events must immediately appear in Calendar.app
   - Support reading from existing calendars
   - Handle calendar permissions gracefully

3. **Event attributes**:
   - Title (required)
   - Date and time (required)
   - Duration (optional, default: 1 hour)
   - Description (optional)
   - Calendar selection (optional, defaults to primary calendar)
   - Recurring events (optional, for future enhancement)

4. **User experience**:
   - Simple, intuitive command syntax
   - Clear feedback on success/failure
   - Error handling for invalid dates, missing permissions, etc.
   - Support for relative dates like "today", "tomorrow", "next Monday"

5. **Installation**:
   - Should be easily installable on macOS (via Homebrew, pip, cargo, or simple binary)
   - Minimal dependencies
</requirements>

<implementation>
**Architecture**:
- Separate CLI layer from EventKit interface layer
- Create a bridge/wrapper to interact with EventKit (Python: PyObjC, Rust: objc crate)
- Store event metadata locally (optional: SQLite) for quick lookups, but source of truth is EventKit

**Technology Decision**:
1. If choosing Python: Use PyObjC to access EventKit directly
2. If choosing Rust: Use `objc` crate to call EventKit, compile to standalone binary
3. If choosing Go: Will be more complex due to Cgo requirements; recommend Python or Rust instead

**Key implementation points**:
- When creating events, use EventKit's `EKEventStore` to save to Calendar
- When listing events, query EventKit for events in specified date range
- When editing/deleting, modify/remove via EventKit (not just local storage)
- Handle the case where Calendar.app requires permission to access - inform user appropriately
- For date parsing, support both absolute (2025-12-25) and relative (tomorrow, next friday)

**What to avoid**:
- Do NOT use AppleScript (user explicitly doesn't want this)
- Do NOT create separate file-based storage only (EventKit is the single source of truth)
- Do NOT attempt to reverse-engineer Calendar.app's database directly (use EventKit API instead)
- Do NOT ignore permission prompts (guide user through Calendar.app permission setup)

</implementation>

<output>
Create a complete, working CLI application with:

1. **Project structure** (adapt to your chosen language):
   ```
   myCal/
   ├── src/
   │   ├── main.rs (or main.py)
   │   ├── eventkit.rs (or eventkit.py) - EventKit bridge
   │   ├── cli.rs (or cli.py) - Command parsing
   │   └── models.rs (or models.py) - Event/Calendar data structures
   ├── Cargo.toml (or pyproject.toml / setup.py)
   ├── README.md
   └── .gitignore
   ```

2. **Deliverables**:
   - Fully functional CLI with all CRUD operations working
   - EventKit integration that writes to/reads from macOS Calendar
   - Help documentation (`myCal --help`)
   - Installation instructions for macOS
   - Example usage documentation

3. **Save as**:
   - Main code files as appropriate for your language choice
   - README.md with setup, usage examples, and troubleshooting
</output>

<verification>
Before declaring the implementation complete:

1. **Functional testing**:
   - Create an event via CLI: `myCal create "Test Event" --date 2025-12-25 --time 14:00`
   - Verify it appears in Calendar.app within seconds
   - Edit the event: `myCal edit EVENT_ID --title "Updated Event"`
   - Verify the change appears in Calendar.app
   - Delete the event and verify it's removed from Calendar.app
   - List events: `myCal list` shows calendar events

2. **Edge case handling**:
   - Invalid date formats are rejected with helpful error
   - Missing permissions are handled gracefully
   - Non-existent event IDs are handled appropriately
   - Multiple calendars are detected and can be targeted

3. **Code quality**:
   - Code is readable and well-commented
   - Error messages are user-friendly
   - Installation instructions are clear and tested

4. **Integration verification**:
   - Events created via CLI appear in Calendar.app immediately
   - Events edited/deleted via CLI reflect in Calendar.app immediately
   - No manual syncing or Calendar.app restart required
</verification>

<success_criteria>
✓ CLI accepts all required commands (create, edit, delete, list, calendars)
✓ Events created via CLI appear in native macOS Calendar immediately
✓ Events edited via CLI update in macOS Calendar immediately
✓ Events deleted via CLI are removed from macOS Calendar immediately
✓ Application handles permissions and errors gracefully
✓ Installation is straightforward (single binary or simple pip/cargo install)
✓ User can manage calendars without leaving the terminal
</success_criteria>
