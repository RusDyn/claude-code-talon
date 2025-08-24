#!/usr/bin/env python3
"""
Talon file syntax validator
Validates .talon files for common syntax issues
"""

import sys
import re
from pathlib import Path


def validate_talon_file(file_path):
    """Validate a single .talon file"""
    errors = []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except Exception as e:
        return [f"Could not read file: {e}"]

    has_separator = False

    for i, line in enumerate(lines, 1):
        line_stripped = line.strip()

        # Check for separator
        if line_stripped == "-":
            if has_separator:
                errors.append(f"Line {i}: Multiple separators found")
            has_separator = True
            continue

        # Skip empty lines and comments
        if not line_stripped or line_stripped.startswith("#"):
            continue

        # Before separator should be context matching
        if not has_separator:
            # Context lines should match pattern like "app.name: Something"
            if ":" not in line_stripped:
                errors.append(
                    f"Line {i}: Context line should contain ':' "
                    f"(like 'app.name: VS Code')"
                )
        else:
            # After separator should be voice commands
            if ":" in line_stripped and not line.startswith((" ", "\t")):
                # This looks like a voice command
                command_part, action_part = line_stripped.split(":", 1)
                command_part = command_part.strip()
                action_part = action_part.strip()

                # Allow empty action part for multi-line commands
                # (action continues on next indented lines)
                if not action_part:
                    # Check if next line is indented (multi-line command)
                    if i < len(lines):
                        next_line = lines[i] if i < len(lines) else ""
                        if not next_line.startswith((" ", "\t")):
                            errors.append(f"Line {i}: Voice command missing action")

                # Check for proper user action format
                if (
                    action_part
                    and action_part.startswith("user.")
                    and not re.match(r"user\.\w+\(.*\)", action_part)
                ):
                    errors.append(
                        f"Line {i}: User action should include parentheses: "
                        f"{action_part}"
                    )

    # File should have a separator unless it's empty
    if not has_separator and any(
        line.strip() and not line.strip().startswith("#") for line in lines
    ):
        errors.append(
            "File should contain a '-' separator between context and commands"
        )

    return errors


def main():
    """Validate all provided .talon files"""
    if len(sys.argv) < 2:
        print("Usage: validate_talon.py <file1.talon> [file2.talon] ...")
        sys.exit(1)

    total_errors = 0

    for file_path in sys.argv[1:]:
        path = Path(file_path)
        if not path.exists():
            print(f"Error: File {file_path} not found")
            total_errors += 1
            continue

        if not path.suffix == ".talon":
            continue

        errors = validate_talon_file(path)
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
        print("\n✅ All Talon files are valid!")
        sys.exit(0)


if __name__ == "__main__":
    main()
