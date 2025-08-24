# Configurable settings for Claude Code Talon commands
# This file loads configuration from JSON files for easier editing

import json
import os

# Get the directory containing this settings file
SETTINGS_DIR = os.path.dirname(__file__)
CONFIG_DIR = os.path.join(SETTINGS_DIR, "config")


def load_json_config(filename):
    """Load configuration from JSON file"""
    filepath = os.path.join(CONFIG_DIR, filename)
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: Config file {filename} not found")
        return {}
    except json.JSONDecodeError as e:
        print(f"Error parsing {filename}: {e}")
        return {}


# Load all configuration files
prompts_config = load_json_config("prompts.json")
linting_config = load_json_config("linting.json")
terminal_config = load_json_config("terminal.json")
constants_config = load_json_config("constants.json")

# Extract constants
DEFAULT_FOCUS_DELAY = constants_config.get("defaults", {}).get("focus_delay", 200)
DEFAULT_RESTART_DELAY = constants_config.get("defaults", {}).get("restart_delay", 500)
MAX_NUMBERS = constants_config.get("defaults", {}).get("max_numbers", 10)

# Generate Claude prompts from JSON configuration
CLAUDE_PROMPTS = {}

# Get prompt templates
templates = prompts_config.get("templates", {})

# Generate analysis prompts
analysis_actions = prompts_config.get("analysis_actions", [])
for action in analysis_actions:
    if "analyze" in templates:
        CLAUDE_PROMPTS[action] = templates["analyze"].format(action=action)

# Generate modification prompts
modifications = prompts_config.get("modifications", {})
for key, values in modifications.items():
    if "modify" in templates:
        CLAUDE_PROMPTS[key] = templates["modify"].format(**values)

# Generate feature addition prompts
features = prompts_config.get("features", {})
for key, feature in features.items():
    if "add_feature" in templates:
        CLAUDE_PROMPTS[key] = templates["add_feature"].format(feature=feature)

# Generate issue checking prompts
issue_types = prompts_config.get("issue_types", {})
for key, issue_type in issue_types.items():
    if "check_for" in templates:
        CLAUDE_PROMPTS[key] = templates["check_for"].format(issue_type=issue_type)

# Add manual prompts
manual_prompts = prompts_config.get("manual_prompts", {})
CLAUDE_PROMPTS.update(manual_prompts)

# Generate linting commands from JSON configuration
LINTING_COMMANDS = {}

# Get tool lists
python_tools = linting_config.get("python_tools", [])
js_tools = linting_config.get("js_tools", [])
general_tools = linting_config.get("general_tools", [])

# Get tool command mappings
tool_commands = linting_config.get("tool_commands", {})

# Generate Python tool commands
python_cmds = tool_commands.get("python", {})
for tool in python_tools:
    if tool in python_cmds:
        LINTING_COMMANDS[f"run {tool}"] = python_cmds[tool]

# Generate JS tool commands
js_cmds = tool_commands.get("javascript", {})
for tool in js_tools:
    if tool in js_cmds:
        LINTING_COMMANDS[f"run {tool}"] = js_cmds[tool]

# Generate general tool commands
general_cmds = tool_commands.get("general", {})
for tool in general_tools:
    if tool in general_cmds:
        LINTING_COMMANDS[f"run {tool}"] = general_cmds[tool]

# Add fallback commands
fallback_commands = linting_config.get("fallback_commands", {})
for cmd_name, cmd_list in fallback_commands.items():
    LINTING_COMMANDS[cmd_name] = " || ".join(cmd_list)

# Terminal settings from JSON
terminal_settings = terminal_config.get("settings", {})
TERMINAL_SETTINGS = {
    "default_terminal_name": terminal_settings.get("default_terminal_name", "claude"),
    "focus_delay_ms": terminal_settings.get("focus_delay_ms", DEFAULT_FOCUS_DELAY),
    "restart_delay_ms": terminal_settings.get(
        "restart_delay_ms", DEFAULT_RESTART_DELAY
    ),
    "max_numbers": terminal_settings.get("max_numbers", MAX_NUMBERS),
}

# Batch sequences and other terminal config
BATCH_SEQUENCES = terminal_config.get("batch_sequences", {})
NUMBER_WORDS = terminal_config.get("number_words", [])
