-
# Linting and code quality commands using configurable settings

# Python linting
run flake: user.claude_run_command("run flake")
run black: user.claude_run_command("run black")
run mypy: user.claude_run_command("run mypy")
run pylint: user.claude_run_command("run pylint")

# JavaScript/TypeScript linting
run eslint: user.claude_run_command("run eslint")
run prettier: user.claude_run_command("run prettier")
run typescript: user.claude_run_command("run typescript")

# General commands
check code: user.claude_run_command("check code")
format code: user.claude_run_command("format code")
run tests: user.claude_run_command("run tests")
build project: user.claude_run_command("build project")

# Alternative pronunciations
run linter: user.claude_run_command("check code")
test code: user.claude_run_command("run tests")
