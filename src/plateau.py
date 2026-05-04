"""
plateau.py
==========

Role:
    Defines the Plateau class, which represents the rectangular grid
    on Mars where the rovers operate.

Contains:
    - Plateau: a class that stores the grid bounds, validates whether
      a given (x, y) coordinate is inside the grid, AND tracks which
      cells are currently occupied by rovers (collision detection).

Design note:
    The plateau is the single source of truth for the state of the
    world: its shape (bounds) AND its current occupancy. Rovers ask
    the plateau before moving — they never track each other directly.
    This keeps the rover logic simple and avoids tangled references
    between rovers.
"""


class Plateau:
    """
    Represents the rectangular plateau on Mars.

    The lower-left corner is always (0, 0).
    The upper-right corner is provided when the plateau is created.

    Attributes:
        max_x (int): the maximum x coordinate (inclusive).
        max_y (int): the maximum y coordinate (inclusive).
        occupied_positions (set): set of (x, y) tuples currently
            occupied by rovers. Using a set gives O(1) lookup,
            which matters if we ever scale to many rovers.
    """

    def __init__(self, max_x: int, max_y: int) -> None:
        # Defensive validation: a plateau with negative bounds makes no sense.
        # Failing fast here saves us from bugs later.
        if max_x < 0 or max_y < 0:
            raise ValueError(
                f"Plateau dimensions must be non-negative, "
                f"got max_x={max_x}, max_y={max_y}"
            )

        # Store the bounds. We use "max_" prefix to make it crystal clear
        # these are inclusive upper bounds, not sizes.
        self.max_x = max_x
        self.max_y = max_y

        # NEW: track occupied cells.
        # We use a SET (not a list) for two reasons:
        #   1. O(1) membership check — `in` is constant time on sets.
        #   2. Sets reject duplicates automatically.
        self.occupied_positions: set = set()

    def is_within_bounds(self, x: int, y: int) -> bool:
        """
        Check if the coordinate (x, y) lies inside the plateau.

        Args:
            x: the x coordinate to check.
            y: the y coordinate to check.

        Returns:
            True if (x, y) is on the grid, False otherwise.
        """
        return 0 <= x <= self.max_x and 0 <= y <= self.max_y

    # -----------------------------------------------------------------------
    # Occupancy / collision detection - This part means the plateau is no longer just a passive data holder, 
    # but an active participant in enforcing the rules of the world. 
    # Rovers will interact with these methods to ensure they don't move into occupied cells or off the grid.
    # -----------------------------------------------------------------------
    def is_occupied(self, x: int, y: int) -> bool:
        """
        Check if a cell is currently occupied by a rover.

        Args:
            x: the x coordinate to check.
            y: the y coordinate to check.

        Returns:
            True if some rover is currently at (x, y), False otherwise.

        Why a method and not direct set access?
            Encapsulation. Callers shouldn't have to know we use a set
            internally. If we ever change the data structure (e.g. to
            a 2D array for very dense grids), only this class changes.
        """
        return (x, y) in self.occupied_positions

    def occupy(self, x: int, y: int) -> None:
        """
        Mark a cell as occupied.

        Called when a rover lands or moves into a new cell.

        Raises:
            ValueError: if the cell is outside the plateau, or if it's
                        already occupied. We fail fast so a bug in
                        movement logic surfaces immediately instead
                        of silently corrupting state.
        """
        if not self.is_within_bounds(x, y):
            raise ValueError(
                f"Cannot occupy ({x}, {y}) — outside plateau bounds."
            )
        if self.is_occupied(x, y):
            raise ValueError(
                f"Cannot occupy ({x}, {y}) — cell is already occupied."
            )
        self.occupied_positions.add((x, y))

    def vacate(self, x: int, y: int) -> None:
        """
        Mark a cell as no longer occupied.

        Called when a rover moves OUT of a cell. We use `discard`
        instead of `remove` so vacating an empty cell is a no-op
        rather than an error — this is more forgiving and matches
        the "best-effort" semantics of moving.
        """
        self.occupied_positions.discard((x, y))

    def __repr__(self) -> str:
        return (
            f"Plateau(max_x={self.max_x}, max_y={self.max_y}, "
            f"occupied={len(self.occupied_positions)})"
        )