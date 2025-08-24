# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains a **Talon voice control configuration** specifically designed for hands-free interaction with Claude Code in VS Code terminals. Talon is a free hands-free input replacement that provides voice control, eye tracking, and noise recognition for computer interaction, with Python scripting for customization.

The goal is to enable voice-driven development workflows without keyboard dependency, targeting developers who need hands-free coding capabilities or want to reduce hand strain. This configuration is designed to be self-contained without dependencies on the Talon Community user file set.

## Repository Structure

- `claude.talon` - Core Talon configuration file for voice commands
- `todo.md` - Project roadmap and feature implementation plan
- Target structure (from todo.md):
  - `/commands/` directory for organized Talon command files
  - `settings.py` for configurable prompts and variables

## Key Architecture Concepts

### Talon Configuration Format
Talon uses `.talon` files located in the `~/.talon/user` directory with this syntax:
```
# Context matching (optional)
os: windows
app.exe: Code.exe
-
# Voice commands
command phrase: action(parameters)
```

Key syntax elements:
- **Context matching**: Define when commands are active (OS, app, window title)
- **Separator**: `-` separates context from commands
- **Voice commands**: `spoken phrase: action_sequence`
- **Actions**: `key()` for keystrokes, `insert()` for text, `sleep()` for delays
- **Comments**: Lines starting with `#`

Current implementation:
- Targets Windows (`os: windows`) and VS Code (`app.exe: Code.exe`)
- Uses `claude <user.text>$` pattern with `$` capturing variable text
- Executes `key(ctrl-alt-shift-c)`, `sleep(200ms)`, `insert(text)`, `key(enter)`

### Voice Command Categories (Planned)
1. **Multi-instance VS Code switching** - Navigate between VS Code windows
2. **Terminal control** - Maximize, restart, and focus Claude terminal
3. **Linting commands** - Voice-activated code quality checks
4. **Predefined Claude prompts** - Pre-configured common requests
5. **Text dictation** - Direct speech-to-text input to Claude terminal
6. **Numeric answers** - Quick option selection (1, 2, 3)

### Implementation Requirements
- All commands must target VS Code terminal named `claude`
- Include `sleep()` delays for proper VS Code focus timing (currently 200ms)
- Self-contained with no external Talon Community user file set dependencies
- Automatic terminal restart/refocus on command failure
- Files placed in `~/.talon/user` directory for Talon to recognize
- Cross-platform support planned (currently Windows-focused)
- Follow Talon community best practices for accessibility and usability

### Development Resources
- **Official Documentation**: https://talonvoice.com/docs
- **Community Wiki**: https://talon.wiki/ (community-maintained)
- **Support**: Talon Slack community
- **Installation**: Talon is free and supports macOS, Linux, Windows

## Current State

The repository contains a minimal proof-of-concept with:
- Basic voice command structure (`claude <user.text>$`)
- Windows-specific VS Code targeting
- Simple key combination and text insertion workflow

This is the initial implementation stage - most features from the todo.md roadmap are pending development.
