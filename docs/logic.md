# 🧭 Movement, Rotation & Direction Logic

## 1. The coordinate system

```
    y
    │
  5 │ . . . . . .
  4 │ . . . . . .
  3 │ . . . . . .       N    (y+1)
  2 │ . . . . . .       │
  1 │ . . . . . .   W ──┼──▶ E   (x+1)
  0 │ . . . . . .       │
    └──────────── x     S    (y-1)
      0 1 2 3 4 5
```

| Heading | dx | dy |
|---------|----|----|
| N       |  0 | +1 |
| E       | +1 |  0 |
| S       |  0 | -1 |
| W       | -1 |  0 |

## 2. The rotation trick

```python
DIRECTIONS = ["N", "E", "S", "W"]
#               0    1    2    3
```

Clockwise order means:
- **Right turn** = `(index + 1) % 4`
- **Left turn**  = `(index - 1) % 4`

Python's `(-1) % 4 == 3`, so wrapping just works.

### Why is this better than if/elif?

```python
# ❌ Verbose, 4 places to make a typo
if heading == "N":
    new_heading = "W"
elif heading == "E":
    new_heading = "N"
# ...

# ✅ Clean, 2 lines
i = DIRECTIONS.index(heading)
new_heading = DIRECTIONS[(i - 1) % 4]
```

## 3. Movement & boundary checking

1. Look up `(dx, dy)` from `MOVEMENT_VECTORS[heading]`.
2. Compute `new_x = x + dx`, `new_y = y + dy`.
3. Ask the plateau: `is_within_bounds(new_x, new_y)`.
4. If yes → update. If no → ignore.

## 4. Walking through the official example

Rover 1: starts at `1 2 N`, executes `LMLMLMLMM`.

| Step | Cmd | Heading | x | y |
|------|-----|---------|---|---|
| start|     | N       | 1 | 2 |
| 1    | L   | W       | 1 | 2 |
| 2    | M   | W       | 0 | 2 |
| 3    | L   | S       | 0 | 2 |
| 4    | M   | S       | 0 | 1 |
| 5    | L   | E       | 0 | 1 |
| 6    | M   | E       | 1 | 1 |
| 7    | L   | N       | 1 | 1 |
| 8    | M   | N       | 1 | 2 |
| 9    | M   | N       | 1 | 3 |


**Final:** `1 3 N`