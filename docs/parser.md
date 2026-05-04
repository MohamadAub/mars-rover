# 📄 parser.py — File Documentation

## Purpose

Turns raw text from `input.txt` into clean Python objects. Only file that
knows about input format.

## What it contains

- `parse_input(file_path)` — public entry point.
- `_parse_plateau(line)` — private helper.
- `_parse_rover(line, plateau)` — private helper.
- `_validate_instructions(line)` — private helper.

## Internal logic

```
parse_input(file_path)
    ├── open file (with context manager)
    ├── strip blank lines
    ├── line[0]    ──▶ _parse_plateau()        ──▶ Plateau
    ├── line[1::2] ──▶ _parse_rover()          ──▶ Rover
    ├── line[2::2] ──▶ _validate_instructions()──▶ str
    └── return (plateau, [(rover, instructions), ...])
```

## Tolerance for messy input

**Allowed:** blank lines, lowercase headings, stray spaces in instructions.
**NOT allowed:** wrong field counts, non-integer coords, unknown chars.

## Interactions

| Other file | Usage |
|------------|-------|
| `plateau.py` | Imports `Plateau`, creates instance. |
| `rover.py` | Imports `Rover`, creates instances. |
| `main.py` | Calls `parse_input()`. |

## Why this design?

### Why isolate parsing?
The parser is the **boundary** between messy text and clean objects. Swap
formats? Only this file changes.

### Why functions instead of a `Parser` class?
Parsing is **stateless** — input in, objects out. Functions are honest here.