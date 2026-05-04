# 🪜 Step-by-Step Build Guide

## ✅ Step 1 — Set up project structure

```powershell
mkdir mars-rover
cd mars-rover
mkdir src tests docs
```

## ✅ Step 2 — Build `Plateau` first

Simplest, most independent piece. `is_within_bounds(x, y)` is the only behavior.

## ✅ Step 3 — Build `Rover`

Uses `DIRECTIONS = ["N", "E", "S", "W"]` (clockwise) so rotation is `± 1 % 4`.
Uses `MOVEMENT_VECTORS` dictionary for movement.
Uses a command dispatch table in `execute()`.

## ✅ Step 4 — Build `parser`

Public function `parse_input(file_path)`. Private helpers for each piece.

## ✅ Step 5 — Build `main`

Thin orchestrator. Reads CLI, calls parser, runs rovers, prints output.

## ✅ Step 6 — Create input file

Place `input.txt` in the project root.

## ✅ Step 7 — Run it

```powershell
python src/main.py input.txt
```

## ✅ Step 8 — Write tests

```powershell
pip install pytest
python -m pytest tests/ -v
```

## ✅ Step 9 — Write docs

README + architecture + logic + per-file docs.