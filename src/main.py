"""
main.py
=======

Role:
    The entry point of the Mars Rover program.

Contains:
    - main(): orchestrates the whole flow:
        1. Read the input file path from the command line.
        2. Parse the input into a Plateau and a list of Rovers.
        3. Execute each rover's instructions sequentially.
        4. Print each rover's final position.

Design note:
    main.py is intentionally tiny. It does NOT contain rover logic,
    parsing logic, or grid logic. It just glues the pieces together.
    This is the "Composition Root" pattern — the one place where
    everything is wired up.
"""

import sys

from parser import parse_input


def main(argv: list) -> int:
    """
    Program entry point.

    Args:
        argv: command-line arguments (sys.argv-style).

    Returns:
        An integer exit code: 0 for success, non-zero for errors.

    Why return an int?
        Returning a status code (instead of calling sys.exit directly)
        makes main() easy to test. The OS gets the exit code from
        whoever called main().
    """
    # argv[0] is the script name itself, so we expect exactly 1 extra arg.
    if len(argv) != 2:
        print("Usage: python main.py <input_file>", file=sys.stderr)
        return 1

    input_path = argv[1]

    # We wrap the work in a try/except so the user sees a clean error
    # message instead of a raw Python traceback.
    try:
        plateau, rovers = parse_input(input_path)
    except FileNotFoundError:
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error parsing input: {e}", file=sys.stderr)
        return 1

    # Run each rover sequentially, as required by the spec:
    # "Each rover will be finished sequentially, which means that the
    #  second rover won't start to move until the first one has finished."
    for rover, instructions in rovers:
        rover.execute(instructions)
        # Print the final position immediately after each rover finishes.
        print(rover.position())

    return 0


# This guard makes the file safe to import from tests without
# accidentally running main(). It's a Python idiom every dev should know.
if __name__ == "__main__":
    sys.exit(main(sys.argv))