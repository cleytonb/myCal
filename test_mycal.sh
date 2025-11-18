#!/bin/bash
# Test script for myCal - Automated testing of all features

set -e  # Exit on error

MYCAL="python3 myCal"
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "========================================="
echo "myCal Test Suite"
echo "========================================="
echo ""

# Test counter
TESTS_PASSED=0
TESTS_FAILED=0

# Function to print test results
pass() {
    echo -e "${GREEN}✓ PASS${NC}: $1"
    ((TESTS_PASSED++))
}

fail() {
    echo -e "${RED}✗ FAIL${NC}: $1"
    ((TESTS_FAILED++))
}

info() {
    echo -e "${YELLOW}ℹ INFO${NC}: $1"
}

# Test 1: Help command
echo "Test 1: Help command"
if $MYCAL --help > /dev/null 2>&1; then
    pass "Help command works"
else
    fail "Help command failed"
fi
echo ""

# Test 2: Calendars command
echo "Test 2: List calendars"
if $MYCAL calendars > /dev/null 2>&1; then
    pass "Calendars command works"
else
    fail "Calendars command failed"
fi
echo ""

# Test 3: Create event with absolute date
echo "Test 3: Create event with absolute date"
EVENT_OUTPUT=$($MYCAL create "Test Event 1" --date 2025-12-25 --time 14:00 --duration 60 2>&1)
if echo "$EVENT_OUTPUT" | grep -q "Event created successfully"; then
    EVENT_ID_1=$(echo "$EVENT_OUTPUT" | grep "Event ID:" | awk '{print $3}')
    pass "Created event with absolute date (ID: $EVENT_ID_1)"
else
    fail "Failed to create event with absolute date"
fi
echo ""

# Test 4: Create event with relative date
echo "Test 4: Create event with relative date (tomorrow)"
EVENT_OUTPUT=$($MYCAL create "Test Event 2" --date tomorrow --time 10:30 --duration 30 2>&1)
if echo "$EVENT_OUTPUT" | grep -q "Event created successfully"; then
    EVENT_ID_2=$(echo "$EVENT_OUTPUT" | grep "Event ID:" | awk '{print $3}')
    pass "Created event with relative date (ID: $EVENT_ID_2)"
else
    fail "Failed to create event with relative date"
fi
echo ""

# Test 5: Create event with date math
echo "Test 5: Create event with date math (+3)"
EVENT_OUTPUT=$($MYCAL create "Test Event 3" --date "+3" --time 15:00 --duration 45 2>&1)
if echo "$EVENT_OUTPUT" | grep -q "Event created successfully"; then
    EVENT_ID_3=$(echo "$EVENT_OUTPUT" | grep "Event ID:" | awk '{print $3}')
    pass "Created event with date math (ID: $EVENT_ID_3)"
else
    fail "Failed to create event with date math"
fi
echo ""

# Test 6: List events
echo "Test 6: List events"
if $MYCAL list --date tomorrow > /dev/null 2>&1; then
    pass "List command works"
else
    fail "List command failed"
fi
echo ""

# Test 7: Show event details
echo "Test 7: Show event details"
if [ -n "$EVENT_ID_2" ]; then
    if $MYCAL show "$EVENT_ID_2" > /dev/null 2>&1; then
        pass "Show command works"
    else
        fail "Show command failed"
    fi
else
    info "Skipping show test (no event ID)"
fi
echo ""

# Test 8: Edit event
echo "Test 8: Edit event title"
if [ -n "$EVENT_ID_2" ]; then
    if $MYCAL edit "$EVENT_ID_2" --title "Updated Test Event 2" > /dev/null 2>&1; then
        pass "Edit command works"
    else
        fail "Edit command failed"
    fi
else
    info "Skipping edit test (no event ID)"
fi
echo ""

# Test 9: Edit event time
echo "Test 9: Edit event time"
if [ -n "$EVENT_ID_2" ]; then
    if $MYCAL edit "$EVENT_ID_2" --time 11:00 > /dev/null 2>&1; then
        pass "Edit time works"
    else
        fail "Edit time failed"
    fi
else
    info "Skipping edit time test (no event ID)"
fi
echo ""

# Test 10: Verify edit worked
echo "Test 10: Verify edit"
if [ -n "$EVENT_ID_2" ]; then
    EVENT_DETAILS=$($MYCAL show "$EVENT_ID_2" 2>&1)
    if echo "$EVENT_DETAILS" | grep -q "Updated Test Event 2"; then
        pass "Event title was updated correctly"
    else
        fail "Event title was not updated"
    fi
else
    info "Skipping verify edit test (no event ID)"
fi
echo ""

# Cleanup
echo "========================================="
echo "Cleanup: Deleting test events"
echo "========================================="

if [ -n "$EVENT_ID_1" ]; then
    if $MYCAL delete "$EVENT_ID_1" --confirm > /dev/null 2>&1; then
        info "Deleted test event 1"
    fi
fi

if [ -n "$EVENT_ID_2" ]; then
    if $MYCAL delete "$EVENT_ID_2" --confirm > /dev/null 2>&1; then
        info "Deleted test event 2"
    fi
fi

if [ -n "$EVENT_ID_3" ]; then
    if $MYCAL delete "$EVENT_ID_3" --confirm > /dev/null 2>&1; then
        info "Deleted test event 3"
    fi
fi

echo ""
echo "========================================="
echo "Test Summary"
echo "========================================="
echo -e "Passed: ${GREEN}$TESTS_PASSED${NC}"
echo -e "Failed: ${RED}$TESTS_FAILED${NC}"
echo "========================================="

if [ $TESTS_FAILED -eq 0 ]; then
    echo -e "${GREEN}All tests passed!${NC}"
    exit 0
else
    echo -e "${RED}Some tests failed.${NC}"
    exit 1
fi
