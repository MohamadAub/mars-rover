# plateau.py

## Purpose

Defines `Plateau` — the rectangular grid on Mars. The plateau is the
**single source of truth** for two things:
- the **shape** of the world (its bounds), and
- the **state** of the world (which cells are occupied by rovers).

Rovers ask the plateau before moving — they never track each other.

## What it contains

- `Plateau` class with:
  - `__init__(max_x, max_y)`
  - `is_within_bounds(x, y) -> bool`
  - `is_occupied(x, y) -> bool`   *(collision detection)*
  - `occupy(x, y) -> None`        *(mark a cell as taken)*
  - `vacate(x, y) -> None`        *(free a cell)*
  - `__repr__()`

## Internal logic

### Initialization
- Rejects negative dimensions.
- Stores `max_x` and `max_y` as inclusive upper bounds.
- Initializes an empty `set` of occupied positions.

### Boundary check
```python
return 0 <= x <= self.max_x and 0 <= y <= self.max_y
```

### Occupancy tracking
- `occupied_positions` is a **set** of `(x, y)` tuples → O(1) lookup.
- `occupy(x, y)`:
  - Validates the cell is in bounds.
  - Validates the cell is not already occupied (fails loudly if so).
  - Adds the tuple to the set.
- `vacate(x, y)`:
  - Uses `set.discard()` so vacating an empty cell is a safe no-op.
- `is_occupied(x, y)`:
  - Simple `in` check on the set.

## Why these design choices?

| Choice | Reason |
|--------|--------|
| `set` for occupied cells | O(1) lookup, automatic deduplication. |
| `occupy` raises on conflict | Double-occupy = bug. Fail fast. |
| `vacate` is forgiving | Best-effort semantics, matches "safe rover" policy. |
| Encapsulated as methods | Internal data structure can change without breaking callers. |
| Plateau owns occupancy (not Rover) | Rovers stay simple; world state has one home. |

## Interactions

| Other file | Usage |
|------------|-------|
| `rover.py` | Calls `is_within_bounds`, `is_occupied`, `occupy`, `vacate`. |
| `parser.py` | Creates the `Plateau`. |
| `main.py` | Doesn't import directly. |