# Project checks

## Create

- Put custom check scripts in `checks/` and their tests in `tests/`. Test what the check accepts and rejects.
- If a check should block commits, add it to the existing pre-commit gate in `prek.toml` with a descriptive hook ID.

## Use

Run `prek run -a` after edits and before committing or handing off. Without `-a`, prek uses the staged file selection and can miss unstaged edits.
