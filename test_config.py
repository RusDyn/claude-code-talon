#!/usr/bin/env python3
"""
Simple tests for Talon configuration
Tests that can run outside the Talon environment
"""

import json
import sys
import os
from pathlib import Path

# Add commands directory to path for imports
sys.path.insert(0, str(Path(__file__).parent / "commands"))

def test_json_files_valid():
    """Test that all JSON config files are valid"""
    config_dir = Path(__file__).parent / "commands" / "config"
    json_files = list(config_dir.glob("*.json"))
    
    assert json_files, "No JSON config files found"
    
    for json_file in json_files:
        with open(json_file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                assert data, f"{json_file.name} is empty"
                print(f"✅ {json_file.name}: Valid JSON")
            except json.JSONDecodeError as e:
                raise AssertionError(f"{json_file.name}: Invalid JSON - {e}")

def test_settings_loads():
    """Test that settings.py loads without errors"""
    try:
        from commands.settings import (
            CLAUDE_PROMPTS, 
            LINTING_COMMANDS, 
            TERMINAL_SETTINGS,
            BATCH_SEQUENCES
        )
        
        assert isinstance(CLAUDE_PROMPTS, dict), "CLAUDE_PROMPTS should be dict"
        assert isinstance(LINTING_COMMANDS, dict), "LINTING_COMMANDS should be dict"
        assert isinstance(TERMINAL_SETTINGS, dict), "TERMINAL_SETTINGS should be dict"
        
        # Check some expected keys
        assert "explain" in CLAUDE_PROMPTS, "Missing 'explain' prompt"
        assert "run tests" in LINTING_COMMANDS, "Missing 'run tests' command"
        assert "focus_delay_ms" in TERMINAL_SETTINGS, "Missing focus_delay_ms setting"
        
        print("✅ settings.py: Loads successfully")
        print(f"   - {len(CLAUDE_PROMPTS)} prompts loaded")
        print(f"   - {len(LINTING_COMMANDS)} linting commands loaded")
        
    except Exception as e:
        raise AssertionError(f"settings.py failed to load: {e}")

def test_talon_files_syntax():
    """Basic syntax check for .talon files"""
    talon_files = list(Path(__file__).parent.glob("**/*.talon"))
    
    assert talon_files, "No .talon files found"
    
    for talon_file in talon_files:
        with open(talon_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Check for separator
        if content.strip() and not content.startswith('#'):
            assert '-' in content, f"{talon_file.name}: Missing separator '-'"
        
        # Check for user actions are properly formatted
        lines = content.split('\n')
        for i, line in enumerate(lines, 1):
            if 'user.' in line and ':' in line:
                action_part = line.split(':', 1)[1].strip()
                if action_part.startswith('user.') and '(' not in action_part:
                    raise AssertionError(
                        f"{talon_file.name}:{i}: User action missing parentheses: {action_part}"
                    )
        
        print(f"✅ {talon_file.name}: Basic syntax OK")

def test_prompt_generation():
    """Test that prompts are generated correctly"""
    from commands.settings import CLAUDE_PROMPTS
    
    # Test some expected prompts exist
    expected_prompts = [
        "explain", "refactor", "add tests", "debug", 
        "optimize", "security", "review"
    ]
    
    for prompt in expected_prompts:
        assert prompt in CLAUDE_PROMPTS, f"Missing expected prompt: {prompt}"
        assert isinstance(CLAUDE_PROMPTS[prompt], str), f"Prompt {prompt} should be string"
        assert len(CLAUDE_PROMPTS[prompt]) > 10, f"Prompt {prompt} seems too short"
    
    print(f"✅ Prompt generation: {len(expected_prompts)} core prompts verified")

def main():
    """Run all tests"""
    tests = [
        test_json_files_valid,
        test_settings_loads,
        test_talon_files_syntax,
        test_prompt_generation
    ]
    
    print("🧪 Running Talon configuration tests...\n")
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"❌ {test.__name__}: {e}")
            return 1
    
    print(f"\n✅ All {len(tests)} tests passed!")
    return 0

if __name__ == "__main__":
    sys.exit(main())