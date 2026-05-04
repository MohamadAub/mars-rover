"""
parser.py
=========

Role:
    Reads and parses the input file into structured data the rest of
    the program can use.

Contains:
    - parse_input(file_path): the public function. Returns a Plateau
      and a list of (Rover, instructions) tuples.
    - Several small private helpers that each do ONE parsing job.

Design note:
    All "messy string handling" is isolated here. If the input format
    ever changes (e.g. JSON, CSV, command-line args), only this file
    changes. The Rover and Plateau classes don't even know what a
    file is.
"""

from typing import List, Tuple

from plateau import Plateau
from rover import Rover


def parse_input(file_path: str) -> Tuple[Plateau, List[Tuple[Rover, str]]]:
    """
    Parse the input file and return the plateau plus all rovers.

    Args:
        file_path: path to the input file.

    Returns:
        A tuple of:
            - plateau: the Plateau object
            - rovers:  a list of (Rover, instructions_string) tuples,
                       in the order they appear in the file.

    Raises:
        FileNotFoundError: if the file doesn't exist.
        ValueError: if the file content is malformed.
    """
    # Read the whole file, strip blank lines and surrounding whitespace.
    # We use a context manager ('with') so the file is closed automatically,
    # even if an error happens mid-read.
    with open(file_path, "r", encoding="utf-8") as f:
        # Build a list of clean, non-empty lines.
        lines = [line.strip() for line in f if line.strip()]

    # The file must have at least:
    #   1 line for the plateau
    #   2 lines per rover (position + instructions)
    # So the minimum valid file has 3 lines (plateau + 1 rover).
    if len(lines) < 3:
        raise ValueError(
            "Input file must contain at least a plateau line and one rover "
            "(position + instructions)."
        )

    # First line: the plateau dimensions.
    plateau = _parse_plateau(lines[0])

    # Remaining lines: rovers. Each rover takes exactly 2 lines.
    # If we have an odd number of rover lines, something is wrong.
    rover_lines = lines[1:]
    if len(rover_lines) % 2 != 0:
        raise ValueError(
            "Each rover requires exactly 2 lines (position and instructions). "
            f"Got {len(rover_lines)} rover lines."
        )

    rovers: List[Tuple[Rover, str]] = []

    # Walk through rover lines two at a time using a step of 2.
    # range(start, stop, step) is the idiomatic Python way.
    for i in range(0, len(rover_lines), 2):
        position_line = rover_lines[i]
        instructions_line = rover_lines[i + 1]

        rover = _parse_rover(position_line, plateau)
        instructions = _validate_instructions(instructions_line)

        rovers.append((rover, instructions))

    return plateau, rovers


# ---------------------------------------------------------------------------
# Private helpers (prefixed with underscore by convention).
# Each helper has ONE narrow job — easy to test, easy to reason about.
# ---------------------------------------------------------------------------

def _parse_plateau(line: str) -> Plateau:
    """
    Parse a plateau line like '5 5' into a Plateau object.
    """
    parts = line.split()
    if len(parts) != 2:
        raise ValueError(
            f"Plateau line must have exactly 2 numbers, got: '{line}'"
        )

    try:
        max_x, max_y = int(parts[0]), int(parts[1])
    except ValueError:
        # Re-raise with a more helpful message.
        raise ValueError(
            f"Plateau coordinates must be integers, got: '{line}'"
        )

    return Plateau(max_x, max_y)


def _parse_rover(line: str, plateau: Plateau) -> Rover:
    """
    Parse a rover position line like '1 2 N' into a Rover object.
    """
    parts = line.split()
    if len(parts) != 3:
        raise ValueError(
            f"Rover position must be 'x y heading', got: '{line}'"
        )

    try:
        x, y = int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError(
            f"Rover coordinates must be integers, got: '{line}'"
        )

    heading = parts[2].upper()  # Tolerate lowercase input — small UX win.

    # The Rover constructor will validate heading + bounds for us.
    return Rover(x, y, heading, plateau)


def _validate_instructions(line: str) -> str:
    """
    Make sure the instruction string only contains L, R, or M.

    Returns the cleaned instruction string.
    """
    cleaned = line.upper().replace(" ", "")  # Be tolerant of stray spaces.
    valid_chars = {"L", "R", "M"}

    for char in cleaned:
        if char not in valid_chars:
            raise ValueError(
                f"Invalid instruction character '{char}' in line: '{line}'. "
                f"Only L, R, M are allowed."
            )
    return cleaned