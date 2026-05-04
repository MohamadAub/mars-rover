"""
Unit tests for the Plateau class.
Run with:  python -m pytest tests/
"""

import sys
import os

# Make 'src' importable when running tests from the project root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from plateau import Plateau


def test_plateau_within_bounds():
    p = Plateau(5, 5)
    assert p.is_within_bounds(0, 0) is True
    assert p.is_within_bounds(5, 5) is True
    assert p.is_within_bounds(3, 4) is True


def test_plateau_outside_bounds():
    p = Plateau(5, 5)
    assert p.is_within_bounds(-1, 0) is False
    assert p.is_within_bounds(0, -1) is False
    assert p.is_within_bounds(6, 5) is False
    assert p.is_within_bounds(5, 6) is False


def test_plateau_rejects_negative_dimensions():
    with pytest.raises(ValueError):
        Plateau(-1, 5)
    with pytest.raises(ValueError):
        Plateau(5, -1)

# ---------------------------------------------------------------------------
# occupancy tests
# These tests verify that the plateau correctly tracks which cells are occupied by rovers, 
# and that it enforces the rules around occupancy (e.g. not allowing two rovers to occupy the same cell, 
# not allowing occupancy outside the bounds of the plateau).
# ---------------------------------------------------------------------------
def test_plateau_starts_with_no_occupied_cells():
    p = Plateau(5, 5)
    assert p.is_occupied(0, 0) is False
    assert p.is_occupied(3, 3) is False


def test_plateau_occupy_marks_cell_as_occupied():
    p = Plateau(5, 5)
    p.occupy(2, 3)
    assert p.is_occupied(2, 3) is True
    # Other cells must still be free.
    assert p.is_occupied(2, 4) is False


def test_plateau_vacate_frees_a_cell():
    p = Plateau(5, 5)
    p.occupy(2, 3)
    p.vacate(2, 3)
    assert p.is_occupied(2, 3) is False


def test_plateau_vacate_empty_cell_is_safe():
    # vacate() should be forgiving — no error if the cell wasn't occupied.
    p = Plateau(5, 5)
    p.vacate(2, 3)  # Should not raise.
    assert p.is_occupied(2, 3) is False


def test_plateau_occupy_outside_bounds_raises():
    p = Plateau(5, 5)
    with pytest.raises(ValueError):
        p.occupy(10, 10)


def test_plateau_double_occupy_raises():
    # Double-occupying the same cell is a programming error — we want
    # it to fail loudly, not silently corrupt state.
    p = Plateau(5, 5)
    p.occupy(1, 1)
    with pytest.raises(ValueError):
        p.occupy(1, 1)