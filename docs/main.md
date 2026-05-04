# 📄 main.py — File Documentation

## Purpose

Entry point. Orchestrates the other modules. Contains no business logic.
This is the **Composition Root** — the one place where pieces wire up.

## What it contains

- `main(argv)` — orchestration function.
- `if __name__ == "__main__":` guard at the bottom.

## Internal logic

```
1. Validate command-line arguments
2. Call parser.parse_input(input_path)
3. For each (rover, instructions):
     ├─ rover.execute(instructions)
     └─ print(rover.position())
4. Return 0 on success
```

## Interactions

| Other file | How `main.py` uses it |
|------------|-----------------------|
| `parser.py` | Calls `parse_input()`. |
| `rover.py` | Calls `rover.execute()` and `rover.position()`. |
| `plateau.py` | Used **indirectly** through the rover. |

## Design decisions

### Why does `main()` return `int`?
Makes it testable. A test can call `main([...])` without exiting.

### Why try/except around the parser?
So users see clean error messages, not Python tracebacks.

### Why no logic in `main()`?
Keeping it thin is a deliberate architectural choice.