# 📋 ToDo: Claude Voice Control Repository

This repository will contain a **self-contained Talon configuration** (no community pack dependencies) designed specifically for working with **Claude Code in VS Code terminals**.
The goal: enable hands-free development and interaction with Claude Code.

---

## 🎯 Objectives

* Provide voice commands to **control and interact with Claude Code terminal(s)** in VS Code.
* Allow users to operate Claude Code almost entirely **without a keyboard**.

---

## ✅ Features To Implement

### 1. Multi-instance VS Code switching

* Voice command to **switch between active VS Code windows/instances**.
* Command format: `switch code` or `switch window <n>`.

### 2. Terminal control

* **Maximize Claude terminal** window in VS Code.
* **Restart Claude terminal**: close existing terminal + launch a new Claude terminal instance.
* Ensure correct focus into terminal named `claude`.

### 3. Linting commands

* Predefined voice commands to run linting (e.g., `run linter`, `check code`).
* Configurable for different project setups.

### 4. Predefined Claude prompts

* A set of **pre-canned commands** that send fixed prompts to Claude.
* Example: `Claude explain`, `Claude refactor`, `Claude add tests`.
* Should be **configurable via a variables file** (e.g., JSON, YAML, or Python dict).

### 5. Text dictation into Claude terminal

* Keyword activation: `Claude …` / `Cloud …` / `Clod …`
* After keyword, **all spoken text is inserted as plain input** into the `claude` terminal.
* If the terminal is not found, automatically restart it.

### 6. Numeric answers for Claude options

* Commands:

  * `Claude 1` → send `1` + Enter
  * `Claude 2` → send `2` + Enter
  * `Claude 3` → send `3` + Enter
* Useful when Claude prompts with option selection.

---

## 🔧 Implementation Notes

* All commands must **always target the VS Code terminal named `claude`**.
* If focus fails, automatically **refocus or restart** the Claude terminal.
* Commands should include **small sleep/delay** to ensure VS Code focus before sending text.
* Repository should be **minimal, self-contained**, with no dependencies on `talonhub/community`.

---

## 📂 Repository Structure (proposal)

```
/Claude
  /commands/
    claude.talon          # core commands for Claude
    claude_control.talon  # switching, maximize, restart
    claude_prompts.talon  # predefined prompts
    claude_numbers.talon  # numeric answers (1–3)
    settings.py           # configurable  
  prompts / variables
  README.md
  TODO.md
```

---

## 📝 Next Steps

1. Add minimal `claude.talon` with basic command → `insert("CLAUDE OK")`.
2. Implement **terminal focus + text dictation**.
3. Add commands for **window switching**, **maximize**, and **restart terminal**.
4. Add **linting commands**.
5. Add **numeric answer commands**.
6. Add **configurable predefined prompts**.