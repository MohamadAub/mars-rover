# rover.py

## Purpose

Defines `Rover` — a single rover with position, heading, and movement.
Rovers respect both the plateau **boundaries** and the **other rovers**
on the plateau (collision detection).

## What it contains

- Constants: `DIRECTIONS`, `MOVEMENT_VECTORS`.
- `Rover` class: `__init__`, `turn_left`, `turn_right`, `move_forward`,
  `execute`, `position`, `__repr__`.

## Internal logic

### Initialization
1. Validates heading (must be N/E/S/W).
2. Validates starting position (must be on plateau).
3. **NEW**: validates the starting cell is not already occupied.
4. **NEW**: registers the rover's position with the plateau via `occupy()`.

### Rotation
Both turns use `DIRECTIONS[(i ± 1) % 4]`. Rotation does NOT affect occupancy.

### Movement (with collision detection)
1. Compute new position from `MOVEMENT_VECTORS[heading]`.
2. Guard 1 — `plateau.is_within_bounds(new_x, new_y)`. If false → ignore.
3. Guard 2 — `plateau.is_occupied(new_x, new_y)`. If true → ignore.
4. Both guards passed:
   - `plateau.vacate(old_x, old_y)`
   - update `self.x`, `self.y`
   - `plateau.occupy(new_x, new_y)`

This three-step update keeps occupancy consistent — old cell freed,
new cell taken, rover state updated.

### Command execution
Dispatch table maps `L → turn_left`, `R → turn_right`, `M → move_forward`.

## Why these design choices?

| Choice | Reason |
|--------|--------|
| Lookup tables | Replaces if/elif chains with data. |
| Plateau injected | Dependency injection — testable. |
| Collision check via plateau | Rovers don't track each other — low coupling. |
| Vacate-then-occupy on move | Keeps plateau state always consistent. |
| Off-grid AND collision = silent ignore | Consistent "safe rover" policy. |

## Interactions

| Other file | Interaction |
|------------|-------------|
| `plateau.py` | Holds reference; calls `is_within_bounds`, `is_occupied`, `occupy`, `vacate`. |
| `parser.py` | Creates Rover instances. |
| `main.py` | Calls `execute()` and `position()`. |