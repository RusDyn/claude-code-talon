#!/usr/bin/env python3
"""
Quick validation script - run this before committing
"""

import subprocess
import sys


def run_command(cmd, description):
    """Run a command and return success/failure"""
    print(f"🔍 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description}: OK")
            return True
        else:
            print(f"❌ {description}: FAILED")
            print(result.stdout)
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ {description}: ERROR - {e}")
        return False


def main():
    """Run all validation checks"""
    print("🧪 Validating Talon configuration...\n")

    checks = [
        ("python test_config.py", "Configuration tests"),
        (
            "python scripts/validate_config.py commands/config/*.json",
            "JSON config validation",
        ),
        ("python scripts/validate_talon.py **/*.talon", "Talon syntax validation"),
        ("python -m py_compile commands/settings.py", "Python syntax check"),
        (
            'python -c "from commands.settings import CLAUDE_PROMPTS; '
            "print(f'✅ Loaded {len(CLAUDE_PROMPTS)} prompts')\"",
            "Settings import test",
        ),
    ]

    all_passed = True

    for cmd, description in checks:
        if not run_command(cmd, description):
            all_passed = False
        print()

    if all_passed:
        print("🎉 All validation checks passed! Ready to commit.")
        return 0
    else:
        print("❌ Some validation checks failed. Please fix before committing.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
