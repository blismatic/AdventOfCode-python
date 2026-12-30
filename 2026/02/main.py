from collections import Counter
from pprint import pprint

from aocd import get_data

with open("2026/02/example_input.txt", "r") as infile:
    example_input = infile.read()


def parse(puzzle_input: str):
    """Parse input."""
    result = puzzle_input.strip()

    pprint(result)
    print()
    return result


def part1(data):
    """Solve and return the answer to part 1."""
    waypoints = ["r", "o", "y", "g", "b", "v"]
    positions = {waypoint: i for i, waypoint in enumerate(waypoints)}

    current_index = 0
    distance = 0

    for instruction in data:
        next_index = positions[instruction]
        distance += (next_index - current_index) % len(waypoints) or len(waypoints)
        current_index = next_index

    return distance


def part2(data):
    """Solve and return the answer to part 2."""
    reversed_waypoints = ["r", "v", "b", "g", "y", "o"]

    counts = Counter(data)
    new_instructions = []
    for waypoint in reversed_waypoints:
        new_instructions.extend([waypoint] * counts[waypoint])
    max_distance = part1(new_instructions)
    return max_distance


def solve(puzzle_input) -> tuple:
    """Solve the puzzle for the given input. Returns a tuple containing the answers to part 1 and part 2."""
    data = parse(puzzle_input)
    solution1 = part1(data)
    solution2 = part2(data)

    return solution1, solution2


if __name__ == "__main__":
    # solutions = solve(example_input)
    puzzle_input = get_data(day=2, year=2026)
    solutions = solve(puzzle_input)

    print("\n".join(str(solution) for solution in solutions))
