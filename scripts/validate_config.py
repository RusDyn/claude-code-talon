#!/usr/bin/env python3
"""
JSON configuration validator
Validates JSON config files and checks for required keys
"""

import json
import sys
from pathlib import Path


# Expected structure for each config file
CONFIG_SCHEMAS = {
    "prompts.json": {
        "required_keys": [
            "templates",
            "analysis_actions",
            "modifications",
            "features",
            "issue_types",
        ],
        "optional_keys": ["manual_prompts"],
    },
    "linting.json": {
        "required_keys": [
            "python_tools",
            "js_tools",
            "general_tools",
            "tool_commands",
            "fallback_commands",
        ],
        "optional_keys": [],
    },
    "terminal.json": {
        "required_keys": ["settings", "batch_sequences"],
        "optional_keys": ["number_words"],
    },
    "constants.json": {
        "required_keys": ["defaults", "keybindings"],
        "optional_keys": ["alternative_pronunciations"],
    },
}


def validate_json_file(file_path):
    """Validate a single JSON config file"""
    errors = []
    path = Path(file_path)
    filename = path.name

    # Load and parse JSON
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return [f"Invalid JSON syntax: {e}"]
    except Exception as e:
        return [f"Could not read file: {e}"]

    # Check against schema if we have one
    if filename in CONFIG_SCHEMAS:
        schema = CONFIG_SCHEMAS[filename]

        # Check required keys
        for key in schema["required_keys"]:
            if key not in data:
                errors.append(f"Missing required key: '{key}'")

        # Check for unknown keys
        all_allowed_keys = set(schema["required_keys"] + schema["optional_keys"])
        for key in data.keys():
            if key not in all_allowed_keys:
                errors.append(
                    f"Unknown key: '{key}' (allowed: {sorted(all_allowed_keys)})"
                )

    # File-specific validations
    if filename == "prompts.json":
        if "templates" in data:
            templates = data["templates"]
            for template_name, template_text in templates.items():
                if "{" in template_text and "}" in template_text:
                    # Check that template variables are reasonable
                    import re

                    vars_in_template = re.findall(r"\{(\w+)\}", template_text)
                    if template_name == "analyze" and "action" not in vars_in_template:
                        errors.append(
                            f"Template '{template_name}' should contain "
                            f"{{action}} variable"
                        )

    elif filename == "linting.json":
        if "tool_commands" in data:
            tool_commands = data["tool_commands"]
            # Verify tool lists match command definitions
            if "python" in tool_commands and "python_tools" in data:
                python_tools = data["python_tools"]
                python_commands = tool_commands["python"]
                for tool in python_tools:
                    if tool not in python_commands:
                        errors.append(
                            f"Python tool '{tool}' missing command definition"
                        )

    elif filename == "terminal.json":
        if "settings" in data:
            settings = data["settings"]
            # Check that delay values are reasonable
            for key in ["focus_delay_ms", "restart_delay_ms"]:
                if key in settings:
                    value = settings[key]
                    if not isinstance(value, int) or value < 0 or value > 5000:
                        errors.append(
                            f"Setting '{key}' should be integer between 0-5000ms"
                        )

    return errors


def main():
    """Validate all provided JSON config files"""
    if len(sys.argv) < 2:
        print("Usage: validate_config.py <file1.json> [file2.json] ...")
        sys.exit(1)

    total_errors = 0

    for file_path in sys.argv[1:]:
        path = Path(file_path)
        if not path.exists():
            print(f"Error: File {file_path} not found")
            total_errors += 1
            continue

        if not path.suffix == ".json":
            continue

        errors = validate_json_file(path)
        if errors:
            print(f"\n❌ {file_path}:")
            for error in errors:
                print(f"  {error}")
            total_errors += len(errors)
        else:
            print(f"✅ {file_path}: OK")

    if total_errors > 0:
        print(f"\n❌ Found {total_errors} error(s)")
        sys.exit(1)
    else:
        print("\n✅ All JSON config files are valid!")
        sys.exit(0)


if __name__ == "__main__":
    main()
