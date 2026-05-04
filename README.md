# 🚀 Mars Rover — Python Implementation

A Python implementation of the classic NASA Mars Rover navigation problem.
A squad of rovers is deployed on a rectangular plateau and follows
instructions (L, R, M) to explore the terrain.

## 📋 Requirements

- Python **3.8+**
- (Optional) `pytest` for running the test suite

No external runtime dependencies. Pure Python standard library.

---

## 📁 Project Structure

```
mars-rover/
│
├── src/                     ← Source code
│   ├── __init__.py          (empty — marks the folder as a package)
│   ├── main.py              ← Entry point
│   ├── rover.py             ← Rover class (movement logic)
│   ├── plateau.py           ← Plateau class (grid + occupancy)
│   └── parser.py            ← Input file parsing
│
├── tests/                   ← Unit tests (pytest)
│   ├── __init__.py
│   ├── test_rover.py
│   ├── test_plateau.py
│   └── test_parser.py
│
├── docs/                    ← Full documentation
│   ├── architecture.md      ← Big-picture design
│   ├── step_by_step.md      ← How the project was built
│   ├── logic.md             ← Movement & rotation logic
│   ├── main.md              ← Per-file deep dive
│   ├── rover.md
│   ├── plateau.md
│   └── parser.md
│
├── input.txt                ← Sample input file
├── README.md                ← You are here
├── requirements.txt
└── .gitignore
```

## ▶️ How to Run

From the project root:

```bash
python src/main.py input.txt
```

### Expected output for the sample input

```
1 3 N
5 1 E
```

That's it! The program reads `input.txt`, simulates both rovers, and prints
their final positions.

---

## ▶️ How to Run the Tests

```bash
pip install pytest
python -m pytest tests/ -v
```

You should see **22 tests pass** — covering plateau bounds, rover
rotation and movement, the official examples, input parsing, and
collision detection between rovers.

---

## Input Format

```
5 5             ← plateau upper-right corner (lower-left is 0,0)
1 2 N           ← rover 1 starting position (x y heading)
LMLMLMLMM       ← rover 1 instructions
3 3 E           ← rover 2 starting position
MMRMMRMRRM      ← rover 2 instructions
```

- Plateau lower-left is always `(0, 0)`.
- Headings: `N`, `E`, `S`, `W`.
- Commands: `L` (left), `R` (right), `M` (move forward 1 grid square).
- Order: rovers are processed sequentially — rover 2 doesn't start until rover 1 is done.

## 🎯 Features

- **Spec-compliant** — passes the official NASA test input exactly.
- **Collision detection** — rovers cannot move into a cell occupied
  by another rover. If blocked, the rover stays put (same behavior as
  hitting a plateau edge).
- **Boundary safety** — rovers cannot drive off the plateau.
- **Clean architecture** — separation of concerns; each file has
  one responsibility.
- **Data-driven logic** — directions and movement use lookup tables
  instead of long `if/else` chains.
- **Defensive programming** — invalid input fails fast with clear
  error messages.
- **Fully tested** — 22 unit tests covering every component and edge case.

---

## 📖 Documentation

For deeper technical details, see the [`docs/`](docs/) folder:

| File | Purpose |
|------|---------|
| `architecture.md` | Big-picture system design |
| `step_by_step.md` | How the project was built, step by step |
| `logic.md` | Movement, rotation, and direction logic |
| `main.md`, `rover.md`, `plateau.md`, `parser.md` | Per-file deep dives |


## 🎯 Design Highlights

- **Separation of concerns** — each file owns ONE responsibility.
- **Data-driven logic** — directions and movement use lookup tables, not long if/else chains.
- **Defensive programming** — invalid input fails fast with clear error messages.
- **Fully testable** — 15 unit tests covering every component.


## Author

MOHAMAD EL AYOUBI  

- 📫 Email: mmelayoubii@gmail.com  
- 🔗 LinkedIn: https://www.linkedin.com/in/mohamad-el-ayoubi-48a3301b7/ 
- 🔗 GitHub: https://github.com/MohamadAub