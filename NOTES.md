# Project Notes

## Rules & Skills

### Project Rules (`AGENTS.md`)
- **Scope:** Root `AGENTS.md` (always-on project rules)
- **Guidelines:**
  - This is a small learning project: a Python command-line to-do app.
  - Keep code simple and beginner-friendly.
  - Always explain what you changed in two sentences at the end.
  - Never delete files without asking the user first.

### Python Style Rule (`.agents/rules/python-style.md`)
- **Trigger:** `glob` matching `*.py`
- **Guidelines:**
  - Add type hints to every function.
  - Add a one-line docstring to every function.
  - Use `snake_case` names.

### Code Review Skill (`.agents/skills/code-review/SKILL.md`)
- **Name:** `code-review`
- **Description:** Reviews Python code for bugs, readability, and style when asked to review, check, or critique code.
- **Goal:** Give a short, useful review of the pointed-to code.
- **Instructions:**
  1. Read the mentioned file(s).
  2. Check for bugs, missing error handling, unclear names, and missing type hints or docstrings.
  3. Reply with **Summary** (one sentence), **Problems** (numbered list with line or function name), and **Suggested fix** (short code snippet for the most important problem).
- **Constraints:** Do not edit any files (report only) and keep the review under 10 lines.

## Code Summary (`src/todo.py`)

- **Function signature:** `def add_task(tasks: list[str], task: str) -> list[str]:`
- **Parameters:**
  - `tasks: list[str]` — existing list of task strings
  - `task: str` — task string to append
- **Return type:** `list[str]`
- **Docstring:** `"""Append a task to the to-do list and return the updated list."""`
- **Behavior:** Appends `task` to `tasks` in place via `tasks.append(task)` and returns `tasks`. No other functions, imports, or code exist in the file.
