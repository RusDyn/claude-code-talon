# Configuration Files

These JSON files control the behavior of Claude Code voice commands. Edit them directly to customize prompts, commands, and settings.

## Files Overview

### `prompts.json`
- **templates**: Base prompt templates using Python string formatting
- **analysis_actions**: Words that trigger code analysis (explain, review, etc.)
- **modifications**: Code modification prompts with quality descriptions
- **features**: Feature addition prompts (tests, docs, etc.)
- **issue_types**: Issue checking prompts (security, bugs, etc.)
- **manual_prompts**: Custom prompts that don't use templates

### `linting.json`
- **python_tools**: List of Python development tools
- **js_tools**: List of JavaScript/TypeScript tools
- **general_tools**: Cross-language tools
- **tool_commands**: Specific commands for each tool category
- **fallback_commands**: Cross-platform fallback command chains

### `terminal.json`
- **settings**: Terminal behavior settings (delays, limits)
- **batch_sequences**: Pre-defined command sequences
- **number_words**: Spoken number words for voice recognition

### `constants.json`
- **defaults**: Default timing and behavior values
- **keybindings**: Key combinations used by commands
- **alternative_pronunciations**: Alternative ways to say commands

## Customization Examples

**Add a new prompt:**
```json
// In prompts.json -> manual_prompts
"my_custom": "Please do something custom with this code"
```

**Add a new linting tool:**
```json
// In linting.json -> python_tools
"bandit",
// In linting.json -> tool_commands -> python
"bandit": "bandit -r ."
```

**Change timing:**
```json
// In terminal.json -> settings
"focus_delay_ms": 300
```

Changes take effect after reloading Talon or restarting the application.
