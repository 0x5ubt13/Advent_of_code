import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))

from helper_functions_py import get_input_as_string_array  # noqa: E402


def part1(data):
    result = 0
    return result


def part2(data):
    result = 0
    return result


if __name__ == "__main__":
    filename = "day_11_input.txt" if "--real" in sys.argv else "day_11_test_input.txt"
    data = get_input_as_string_array(HERE / filename)
    print(f"Part 1 solution: {part1(data)}")
    print(f"Part 2 solution: {part2(data)}")
