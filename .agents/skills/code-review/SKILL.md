---
name: code-review
description: Reviews Python code for bugs, readability and style. Use when the user asks to review, check or critique code.
---

# Code Review

## Goal
Give a short, useful review of the code the user points to.

## Instructions
1. Read the file(s) the user mentions.
2. Check for: bugs, missing error handling, unclear names, missing type hints or docstrings.
3. Reply in this format:
   - **Summary:** one sentence
   - **Problems:** numbered list, each with the line or function name
   - **Suggested fix:** a short code snippet for the most important problem

## Constraints
- Do not edit any files. Only report.
- Keep the whole review under 10 lines.