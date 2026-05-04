"""
Unit tests for the parser.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pytest
from parser import parse_input


def test_parse_official_input(tmp_path):
    # tmp_path is a pytest built-in fixture giving us a temp directory.
    input_file = tmp_path / "input.txt"
    input_file.write_text(
        "5 5\n"
        "1 2 N\n"
        "LMLMLMLMM\n"
        "3 3 E\n"
        "MMRMMRMRRM\n"
    )

    plateau, rovers = parse_input(str(input_file))

    assert plateau.max_x == 5
    assert plateau.max_y == 5
    assert len(rovers) == 2

    rover1, instr1 = rovers[0]
    assert rover1.position() == "1 2 N"
    assert instr1 == "LMLMLMLMM"


def test_parse_rejects_odd_rover_lines(tmp_path):
    input_file = tmp_path / "bad.txt"
    input_file.write_text(
        "5 5\n"
        "1 2 N\n"
        "LMLMLMLMM\n"
        "3 3 E\n"
        # Missing instructions for rover 2.
    )
    with pytest.raises(ValueError):
        parse_input(str(input_file))


def test_parse_rejects_invalid_instructions(tmp_path):
    input_file = tmp_path / "bad.txt"
    input_file.write_text(
        "5 5\n"
        "1 2 N\n"
        "LMXM\n"  # 'X' is not a valid command
    )
    with pytest.raises(ValueError):
        parse_input(str(input_file))