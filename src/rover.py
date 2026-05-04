"""
rover.py
========

Role:
    Defines the Rover class, which represents a single robotic rover
    moving on the plateau.

Contains:
    - Rover: holds position (x, y), heading (N/E/S/W), and knows how
      to rotate left/right and move forward.

Design note:
    The rover holds a reference to its plateau so it can ask "can I
    move there?" before moving. This keeps boundary logic where it
    belongs (in Plateau) instead of duplicating it in Rover.
"""

from plateau import Plateau


# ---------------------------------------------------------------------------
# Module-level constants
# ---------------------------------------------------------------------------
# We list the four cardinal directions in CLOCKWISE order.
# This single ordering powers BOTH left-turn and right-turn logic, which is
# why we define it once at the top instead of writing a giant if/elif chain.
DIRECTIONS = ["N", "E", "S", "W"]

# A lookup table mapping each heading to the (dx, dy) offset for one step
# forward. This replaces what would otherwise be 4 if/elif branches with
# a single dictionary lookup — cleaner, faster, easier to extend.
MOVEMENT_VECTORS = {
    "N": (0, 1),    # North: y increases
    "E": (1, 0),    # East:  x increases
    "S": (0, -1),   # South: y decreases
    "W": (-1, 0),   # West:  x decreases
}


class Rover:
    """
    A single rover on the plateau.

    Attributes:
        x (int): current x coordinate.
        y (int): current y coordinate.
        heading (str): one of 'N', 'E', 'S', 'W'.
        plateau (Plateau): the grid this rover lives on.
    """

    def __init__(self, x: int, y: int, heading: str, plateau: Plateau) -> None:
        # Validate the heading immediately — better to fail at construction
        # than to discover a typo halfway through executing instructions.
        if heading not in DIRECTIONS:
            raise ValueError(
                f"Invalid heading '{heading}'. Must be one of {DIRECTIONS}."
            )

        # Validate that the rover is actually placed inside the plateau.
        if not plateau.is_within_bounds(x, y):
            raise ValueError(
                f"Rover starting position ({x}, {y}) is outside plateau {plateau}."
            )
        
        # NEW: validate that no other rover is already on this cell.
        # Two rovers landing on the same square is a setup error — we want
        # this to fail loudly at construction, not later during movement.
        if plateau.is_occupied(x, y):
            raise ValueError(
                f"Cannot place rover at ({x}, {y}) — another rover is "
                f"already there."
            )

        self.x = x
        self.y = y
        self.heading = heading
        self.plateau = plateau

        # NEW: register this rover's position with the plateau.
        # From now on, the plateau knows we're here, and other rovers
        # will see this cell as occupied.
        self.plateau.occupy(self.x, self.y)

    # -----------------------------------------------------------------------
    # Rotation
    # -----------------------------------------------------------------------
    def turn_left(self) -> None:
        """
        Rotate 90° counter-clockwise.

        Trick: since DIRECTIONS is in clockwise order, turning LEFT means
        going one step BACKWARD in the list. We use modulo 4 so that
        going left from "N" wraps around to "W".
        """
        current_index = DIRECTIONS.index(self.heading)
        # (-1) % 4 == 3 in Python, so this wraps cleanly. No if/else needed.
        self.heading = DIRECTIONS[(current_index - 1) % 4]

    def turn_right(self) -> None:
        """
        Rotate 90° clockwise.

        Same trick as turn_left, but we step FORWARD in the list.
        """
        current_index = DIRECTIONS.index(self.heading)
        self.heading = DIRECTIONS[(current_index + 1) % 4]

    # -----------------------------------------------------------------------
    # Movement
    # -----------------------------------------------------------------------
    def move_forward(self) -> None:
        """
        Move one grid square forward in the current heading.

        Design decision:
            If the move would take the rover off the plateau, we
            silently IGNORE it. The spec doesn't say what to do,
            so we choose the safest option: a real rover should
            never drive off a cliff.

            (An alternative is to raise an error. Both are defensible.
             We document the choice clearly so reviewers know it was
             intentional, not a bug.)
        """
        dx, dy = MOVEMENT_VECTORS[self.heading]
        new_x = self.x + dx
        new_y = self.y + dy

        # Two guards: bounds first, then collision.
        # We check bounds first because asking the set about an out-of-bounds cell is meaningless.
        if not self.plateau.is_within_bounds(new_x, new_y):
            return  # Off-grid — stay put.

        if self.plateau.is_occupied(new_x, new_y):
            return  # Another rover is there — stay put.

        # Move is valid. Update the plateau's occupancy state, then our own.
        # Order matters: we vacate FIRST so that if old == new (shouldn't
        # happen but defensively), occupy() doesn't see a "double occupy".
        self.plateau.vacate(self.x, self.y)
        self.x = new_x
        self.y = new_y
        self.plateau.occupy(self.x, self.y)

    # -----------------------------------------------------------------------
    # Command execution
    # -----------------------------------------------------------------------
    def execute(self, instructions: str) -> None:
        """
        Execute a string of instructions, one character at a time.

        Args:
            instructions: a string like "LMLMLMLMM".

        We use a small command dispatch table instead of an if/elif chain.
        Adding a new command in the future means adding one line here.
        """
        # Map command letters to the bound methods that handle them.
        commands = {
            "L": self.turn_left,
            "R": self.turn_right,
            "M": self.move_forward,
        }

        for char in instructions:
            # Skip whitespace/newlines defensively — real input files are messy.
            if char.isspace():
                continue

            action = commands.get(char)
            if action is None:
                raise ValueError(f"Unknown instruction '{char}'.")
            action()  # Call the method.

    # -----------------------------------------------------------------------
    # Output
    # -----------------------------------------------------------------------
    def position(self) -> str:
        """
        Return the rover's position in the format the problem requires:
        '<x> <y> <heading>'  e.g.  '1 3 N'.
        """
        return f"{self.x} {self.y} {self.heading}"

    def __repr__(self) -> str:
        return f"Rover(x={self.x}, y={self.y}, heading='{self.heading}')"