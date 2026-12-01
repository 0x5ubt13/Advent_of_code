import math
import sys
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1]))

from helper_functions_py import get_input_as_int_array  # noqa: E402


def part1(data):
    most_common = Counter(data).most_common(3)
    return math.prod(n for n, _ in most_common)


def part2(data):
    least_common = Counter(data).most_common()[-3:]
    return math.prod(n for n, _ in least_common)


if __name__ == "__main__":
    filename = "day_01_input.txt" if "--real" in sys.argv else "day_01_test_input.txt"
    data = get_input_as_int_array(HERE / filename)
    print(f"Part 1 solution: {part1(data)}")
    print(f"Part 2 solution: {part2(data)}")
