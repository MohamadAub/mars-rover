# 🏛️ Architecture

This document explains the **big-picture design** of the Mars Rover project.

## 1. The 4 components

```
┌────────────────────────────────────────────────────────────┐
│                         main.py                            │
│   The Composition Root — wires everything together         │
└──────────────┬───────────────────────────────────┬─────────┘
               │                                   │
               ▼                                   ▼
        ┌──────────────┐                    ┌────────────┐
        │  parser.py   │  ── creates ──▶    │  Plateau   │
        │              │                    │            │
        │ reads input, │  ── creates ──▶    │   Rover    │
        │  validates,  │                    │            │
        │  builds objs │                    └─────┬──────┘
        └──────────────┘                          │
                                                  │ uses
                                                  ▼
                                            ┌────────────┐
                                            │  Plateau   │
                                            └────────────┘
```

| Module | Role |
|--------|------|
| `main.py` | Entry point. Reads CLI arg, calls parser, drives rovers, prints output. |
| `parser.py` | Reads `input.txt` and turns text into structured objects. |
| `plateau.py` | Models the rectangular grid. Knows its bounds. |
| `rover.py` | Models a single rover. Knows how to rotate and move. |

## 2. Dependency graph

Dependencies only flow one way:

```
main.py  ──▶  parser.py  ──▶  rover.py  ──▶  plateau.py
```

- `plateau.py` depends on nothing.
- `rover.py` depends on `plateau.py` only.
- `parser.py` depends on both.
- `main.py` depends on `parser.py`.

## 3. Why this design?

### a) Separation of Concerns
Each file has ONE reason to change.

### b) Single Responsibility Principle
Each class does ONE thing.

### c) Testability
Small isolated pieces are easy to test.

### d) Composition Root
`main.py` is the ONLY place where pieces are wired together.

## 4. Trade-offs we accepted

| Decision | Trade-off |
|----------|-----------|
| Ignore moves that would go off-grid | Spec is silent. Safer than crashing. Documented. |
| No collision detection between rovers | Spec doesn't ask for it. Easy to add later. |
| Simple text parser | If we ever need JSON, only `parser.py` changes. |
| No external dependencies | Stays simple. `pytest` is dev-only. |