-
# Main Claude Code text dictation command
# For direct speech-to-text input to Claude terminal
claude <user.text>$: user.claude_send_text(text)

# Alternative pronunciations for the main command
cloud <user.text>$: user.claude_send_text(text)
clod <user.text>$: user.claude_send_text(text)

# Basic Claude Code interaction
claude help: user.claude_send_text("/help")
focus claude: user.claude_focus()
restart claude: user.claude_restart()
