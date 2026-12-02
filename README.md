# Advent of Code 2024

Python solutions plus a small helper library.

## Setup (new machine or new venv)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`requirements.txt` installs pytest and the project itself in editable mode
(`-e .`), so `import aoclib` works from anywhere. Edits to `aoclib` apply
immediately; re-run `pip install -e .` only for a new venv or when adding a
new top-level package (list it in `pyproject.toml` under `packages`).

## Layout

| Path | Purpose |
| --- | --- |
| `aoclib/` | Generic helpers (`io`, `parsing`, `grid`) |
| `241201.py` ... `241209.py` | Standalone solutions for days 1-9 |
| `day410.py` ... `day425.py` | Standalone solutions for days 10-25 |
| `inputs/` | Puzzle inputs named for each solution (`2412DD-*` or `day4DD.*`) |

## New day

1. Create a standalone solution file in the repository root.
   - Use `2412DD.py` for days 1-9.
   - Use `day4DD.py` for days 10-25.
2. Add the puzzle input files using the naming convention that matches the
   solution file.
3. Implement `part1` / `part2` when following the standalone script pattern.

Run a solution directly from the repository root:

```powershell
python 241205.py
python day412.py
```

## Tests

```powershell
pytest
```

Also available in the VS Code Testing panel.
