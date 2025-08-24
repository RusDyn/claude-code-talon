-
# Batch commands - demonstrates Python extensibility

# Future extensibility examples:
# claude full check: user.claude_batch_commands(["check code", "run tests", "build project"])
# claude python check: user.claude_batch_commands(["run flake8", "run mypy", "run tests"])
# claude js check: user.claude_batch_commands(["run eslint", "run typescript", "run tests"])

# Example of future number sequence support:
# claude numbers one two three: user.claude_send_numbers([1, 2, 3])

# For now, individual commands work:
claude check all:
    user.claude_run_command("check code")
    sleep(2s)
    user.claude_run_command("run tests")
    sleep(2s)
    user.claude_run_command("build project")
