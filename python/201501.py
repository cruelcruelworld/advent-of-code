def part1(puzzle_input: str):
    floor = 0
    for ch in puzzle_input:
        floor += 1 if ch == "(" else -1
    return floor


def part2(puzzle_input: str):
    floor = 0
    for i, ch in enumerate(puzzle_input, start=1):
        floor += 1 if ch == "(" else -1
        if floor < 0:
            return i
    return -1


if __name__ == "__main__":
    with open(".inputs/201501.txt", "r") as input_file:
        puzzle_input = input_file.read()

    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
