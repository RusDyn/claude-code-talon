-
# Multi-instance VS Code switching
switch code: key(alt-tab)
switch window one:
    key(alt-tab)
    sleep(100ms)
    key(1)
switch window two:
    key(alt-tab)
    sleep(100ms)
    key(2)
switch window three:
    key(alt-tab)
    sleep(100ms)
    key(3)

# Terminal control
maximize claude:
    # Open terminal panel
    key(ctrl-`)
    sleep(200ms)
    # Navigate to Claude terminal if multiple terminals exist
    key(ctrl-shift-5)

restart claude:
    # Open terminal panel to Claude terminal
    key(ctrl-`)
    sleep(200ms)
    # Send Ctrl+C to interrupt current Claude session
    key(ctrl-c)
    sleep(300ms)
    # Start new Claude session
    insert("claude")
    key(enter)

focus claude:
    # Open terminal panel to focus Claude terminal
    key(ctrl-`)
    sleep(200ms)

start claude:
    # Open terminal panel
    key(ctrl-`)
    sleep(200ms)
    # Start Claude Code (only if not already running)
    insert("claude")
    key(enter)
