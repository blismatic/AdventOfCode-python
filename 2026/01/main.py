from collections import Counter
from pprint import pprint

from aocd import get_data

with open("2026/01/example_input.txt", "r") as infile:
    example_input = infile.read()


def parse(puzzle_input: str):
    """Parse input."""
    result = list(map(int, puzzle_input.strip().split("\n")))

    # pprint(result[-3:])
    print()
    return result


def part1(data):
    """Solve and return the answer to part 1."""
    most_common = Counter(data).most_common(3)
    result = 1
    for id_number, count in most_common:
        result *= id_number
    return result


def part2(data):
    """Solve and return the answer to part 2."""
    least_common = Counter(data).most_common()[-3:]
    result = 1
    for id_number, count in least_common:
        result *= id_number
    return result


def solve(puzzle_input) -> tuple:
    """Solve the puzzle for the given input. Returns a tuple containing the answers to part 1 and part 2."""
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


if __name__ == "__main__":
    # solutions = solve(example_input)
    puzzle_input = get_data(day=1, year=2026)
    solutions = solve(puzzle_input)

    print("\n".join(str(solution) for solution in solutions))
