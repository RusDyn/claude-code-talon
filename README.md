# Claude Code Talon Voice Control

A comprehensive **Talon voice control configuration** for hands-free interaction with Claude Code in VS Code terminals. This self-contained configuration enables voice-driven development workflows without keyboard dependency, perfect for developers who need hands-free coding capabilities or want to reduce hand strain.

## 🎯 Overview

This repository provides a complete Talon setup that allows you to:
- Control Claude Code entirely through voice commands
- Switch between VS Code windows and manage terminals
- Execute predefined prompts and linting commands
- Dictate text directly to Claude without typing
- Select options using voice (1, 2, 3, etc.)

## 🚀 Quick Start

### Prerequisites

1. **Install Talon Voice** (free): Download from [talonvoice.com](https://talonvoice.com)
2. **VS Code** with Claude Code extension
3. **Python 3.7+** (for configuration validation)

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/claude-code-talon.git
   ```

2. Copy the configuration to your Talon user directory:
   ```bash
   # On Windows
   cp -r claude-code-talon/* ~/.talon/user/

   # On macOS/Linux
   cp -r claude-code-talon/* ~/.talon/user/
   ```

3. Restart Talon or say "talon reload"

4. Open VS Code and ensure you have a terminal named "claude" running

## 🎤 Voice Commands

### Basic Claude Interaction
- `claude [your text]` - Send text directly to Claude
- `cloud [your text]` - Alternative pronunciation
- `clod [your text]` - Alternative pronunciation
- `claude help` - Show Claude Code help
- `focus claude` - Focus the Claude terminal
- `restart claude` - Restart the Claude terminal

### Terminal Control
- `maximize claude` - Maximize the Claude terminal
- `minimize claude` - Minimize the Claude terminal
- `clear claude` - Clear the Claude terminal
- `scroll up` / `scroll down` - Navigate terminal output

### Window Management
- `switch code` - Switch between VS Code windows
- `switch window [number]` - Switch to specific VS Code window
- `new claude window` - Open new VS Code window with Claude

### Predefined Prompts
- `claude explain` - Ask Claude to explain selected code
- `claude refactor` - Request code refactoring suggestions
- `claude add tests` - Generate test cases
- `claude fix bugs` - Debug and fix issues
- `claude optimize` - Optimize code performance
- `claude document` - Generate documentation

### Linting & Quality
- `run linter` - Execute linting commands
- `check code` - Run code quality checks
- `format code` - Format code using configured formatter
- `run tests` - Execute test suite

### Numeric Responses
- `claude 1` - Send "1" + Enter
- `claude 2` - Send "2" + Enter
- `claude 3` - Send "3" + Enter
- `claude yes` - Send "y" + Enter
- `claude no` - Send "n" + Enter

### Batch Operations
- `claude batch start` - Begin batch command mode
- `claude batch end` - End batch command mode
- `batch [command]` - Execute command in batch mode

## ⚙️ Configuration

### Customizing Prompts

Edit `commands/config/prompts.json` to customize predefined prompts:

```json
{
  "explain": "Please explain this code and how it works",
  "refactor": "How can I refactor this code to be more efficient?",
  "tests": "Generate comprehensive tests for this code",
  "custom_prompt": "Your custom prompt here"
}
```

### Linting Commands

Configure linting in `commands/config/linting.json`:

```json
{
  "python": ["flake8", "black", "mypy"],
  "javascript": ["eslint", "prettier"],
  "typescript": ["tslint", "prettier"]
}
```

### Terminal Settings

Adjust terminal behavior in `commands/config/terminal.json`:

```json
{
  "focus_delay": 200,
  "terminal_name": "claude",
  "auto_restart": true,
  "max_retries": 3
}
```

## 📁 Project Structure

```
claude-code-talon/
├── claude.talon              # Main voice commands
├── commands/                 # Organized command modules
│   ├── claude_actions.py     # Core Python actions
│   ├── claude_batch.talon    # Batch operation commands
│   ├── claude_control.talon  # Terminal/window control
│   ├── claude_linting.talon  # Code quality commands
│   ├── claude_numbers.talon  # Numeric response commands
│   ├── claude_prompts.talon  # Predefined prompt commands
│   ├── settings.py           # Configuration settings
│   └── config/               # Configuration files
│       ├── constants.json    # System constants
│       ├── linting.json      # Linting configurations
│       ├── prompts.json      # Predefined prompts
│       └── terminal.json     # Terminal settings
├── scripts/                  # Utility scripts
│   ├── validate_config.py    # Configuration validator
│   └── validate_talon.py     # Talon syntax validator
├── test_config.py           # Configuration tests
├── validate.py              # Main validation script
├── requirements-dev.txt     # Development dependencies
└── README.md               # This file
```

## 🛠️ Development

### Validation

Run configuration validation:
```bash
python validate.py
```

Run specific validation:
```bash
python scripts/validate_config.py
python scripts/validate_talon.py
```

### Testing

Run tests:
```bash
python test_config.py
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run validation: `python validate.py`
5. Submit a pull request

## 🔧 Troubleshooting

### Common Issues

**Commands not recognized:**
- Ensure Talon is running and microphone is working
- Check that files are in `~/.talon/user/` directory
- Restart Talon: say "talon reload"

**Terminal focus issues:**
- Verify VS Code terminal is named "claude"
- Increase `focus_delay` in `terminal.json`
- Try `restart claude` command

**Configuration errors:**
- Run `python validate.py` to check for issues
- Check JSON syntax in config files
- Ensure all required files are present

### Getting Help

- **Talon Documentation**: [talonvoice.com/docs](https://talonvoice.com/docs)
- **Community Wiki**: [talon.wiki](https://talon.wiki)
- **Talon Slack**: Join the community for support
- **Issues**: Report bugs on GitHub Issues

## 📋 Roadmap

### Current Features ✅
- [x] Basic text dictation to Claude
- [x] Terminal focus and control
- [x] Predefined prompt system
- [x] Numeric response commands
- [x] Configuration validation
- [x] Batch operation support

### Planned Features 🚧
- [ ] Multi-platform optimization
- [ ] Voice feedback system
- [ ] Command history tracking
- [ ] Advanced terminal navigation
- [ ] Integration with more IDEs
- [ ] Machine learning for command prediction

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Acknowledgments

- **Talon Voice** - For providing the amazing voice control platform
- **Anthropic** - For Claude Code and Claude AI
- **Talon Community** - For inspiration and best practices

---

**Note**: This configuration is self-contained and doesn't require the Talon Community user file set. It's designed to work out-of-the-box with just Talon Voice installed.
