"""
Unit tests for the Rover class.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from plateau import Plateau
from rover import Rover


@pytest.fixture
def plateau():
    """A reusable 5x5 plateau for tests."""
    return Plateau(5, 5)


def test_initial_position(plateau):
    rover = Rover(1, 2, "N", plateau)
    assert rover.position() == "1 2 N"


def test_turn_left_cycle(plateau):
    rover = Rover(0, 0, "N", plateau)
    rover.turn_left(); assert rover.heading == "W"
    rover.turn_left(); assert rover.heading == "S"
    rover.turn_left(); assert rover.heading == "E"
    rover.turn_left(); assert rover.heading == "N"


def test_turn_right_cycle(plateau):
    rover = Rover(0, 0, "N", plateau)
    rover.turn_right(); assert rover.heading == "E"
    rover.turn_right(); assert rover.heading == "S"
    rover.turn_right(); assert rover.heading == "W"
    rover.turn_right(); assert rover.heading == "N"


def test_move_forward_north(plateau):
    rover = Rover(2, 2, "N", plateau)
    rover.move_forward()
    assert rover.position() == "2 3 N"


def test_move_forward_blocked_at_boundary(plateau):
    # Facing North at the top row — move should be ignored.
    rover = Rover(0, 5, "N", plateau)
    rover.move_forward()
    assert rover.position() == "0 5 N"


def test_official_example_rover_1(plateau):
    rover = Rover(1, 2, "N", plateau)
    rover.execute("LMLMLMLMM")
    assert rover.position() == "1 3 N"


def test_official_example_rover_2(plateau):
    rover = Rover(3, 3, "E", plateau)
    rover.execute("MMRMMRMRRM")
    assert rover.position() == "5 1 E"


def test_invalid_heading_raises(plateau):
    with pytest.raises(ValueError):
        Rover(0, 0, "X", plateau)


def test_invalid_command_raises(plateau):
    rover = Rover(0, 0, "N", plateau)
    with pytest.raises(ValueError):
        rover.execute("MZM")

# ---------------------------------------------------------------------------
# Collision detection tests
# These tests verify that the rover correctly interacts with the plateau's occupancy logic,
# ensuring that it does not move into occupied cells and that it properly updates the plateau's occupancy when it moves. 
# This is crucial for simulating a realistic world where multiple rovers can exist and interact without directly referencing each other.
# The key principle is that the plateau is the authoritative source of truth about the state of the world, 
# including where rovers are located. Rovers must ask the plateau before moving, 
# and the plateau enforces the rules of occupancy and boundaries. 
# This design keeps the rover logic simple and decoupled from other rovers, 
# while still allowing for complex interactions through the shared state of the plateau.  
# ---------------------------------------------------------------------------
def test_rover_registers_position_on_creation(plateau):
    """When a rover is created, its starting cell must be marked occupied."""
    Rover(2, 2, "N", plateau)
    assert plateau.is_occupied(2, 2) is True


def test_cannot_place_two_rovers_on_same_cell(plateau):
    """Trying to place two rovers on the same cell should fail loudly."""
    Rover(2, 2, "N", plateau)
    with pytest.raises(ValueError):
        Rover(2, 2, "E", plateau)


def test_rover_blocked_by_another_rover(plateau):
    """A rover should not be able to move into a cell occupied by another."""
    # Rover A sits at (2, 3).
    Rover(2, 3, "N", plateau)
    # Rover B at (2, 2) facing North will try to move into (2, 3).
    rover_b = Rover(2, 2, "N", plateau)

    rover_b.move_forward()

    # B should NOT have moved — A is in the way.
    assert rover_b.position() == "2 2 N"


def test_occupancy_updates_after_a_move(plateau):
    """After a move, the old cell must be free and the new one occupied."""
    rover = Rover(1, 1, "N", plateau)
    rover.move_forward()  # Goes to (1, 2)

    assert plateau.is_occupied(1, 1) is False  # Old cell vacated
    assert plateau.is_occupied(1, 2) is True   # New cell occupied
    assert rover.position() == "1 2 N"


def test_two_rovers_can_pass_through_each_others_old_cells(plateau):
    """Once a rover moves away, its old cell is free for others to enter."""
    rover_a = Rover(0, 0, "N", plateau)
    rover_a.move_forward()  # A moves to (0, 1), vacating (0, 0)

    # Now another rover can move into (0, 0).
    rover_b = Rover(1, 0, "W", plateau)
    rover_b.move_forward()  # B moves to (0, 0)

    assert rover_b.position() == "0 0 W"
    assert plateau.is_occupied(0, 0) is True