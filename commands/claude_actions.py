from talon import Module, actions, Context
from .settings import CLAUDE_PROMPTS, LINTING_COMMANDS, TERMINAL_SETTINGS

mod = Module()
ctx = Context()

# Match VS Code across platforms
ctx.matches = r"""
app.name: Visual Studio Code
or app.exe: Code.exe
"""

# Apply context to this module
ctx.settings = {}

@mod.action
def claude_send_prompt(prompt_key: str):
    """Send a predefined Claude prompt"""
    if prompt_key in CLAUDE_PROMPTS:
        prompt = CLAUDE_PROMPTS[prompt_key]
    else:
        prompt = f"Unknown prompt: {prompt_key}"
    
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    actions.insert(prompt)
    actions.key("enter")

@mod.action
def claude_run_command(command_key: str):
    """Run a predefined linting/development command"""
    if command_key in LINTING_COMMANDS:
        command = LINTING_COMMANDS[command_key]
    else:
        command = f"echo 'Unknown command: {command_key}'"
    
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    actions.insert(command)
    actions.key("enter")

@mod.action
def claude_send_text(text: str):
    """Send text to Claude terminal"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    actions.insert(text)
    actions.key("enter")

@mod.action
def claude_send_number(number: str):
    """Send a number to Claude for option selection"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    actions.insert(number)
    actions.key("enter")

@mod.action
def claude_send_numbers(numbers: list):
    """Send multiple numbers in sequence (for future extensibility)"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    for i, num in enumerate(numbers):
        if i > 0:
            actions.sleep("100ms")
        actions.insert(str(num))
        actions.key("enter")

@mod.action
def claude_focus():
    """Focus the Claude terminal"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")

@mod.action
def claude_restart():
    """Restart Claude session"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    actions.key("ctrl-c")
    actions.sleep(f"{TERMINAL_SETTINGS['restart_delay_ms']}ms")
    actions.insert("claude")
    actions.key("enter")
    
@mod.action
def claude_batch_commands(command_list: list):
    """Execute multiple commands in sequence (for future extensibility)"""
    actions.key("ctrl-`")
    actions.sleep(f"{TERMINAL_SETTINGS['focus_delay_ms']}ms")
    for i, cmd in enumerate(command_list):
        if i > 0:
            actions.sleep("500ms")  # Wait between commands
        actions.insert(cmd)
        actions.key("enter")