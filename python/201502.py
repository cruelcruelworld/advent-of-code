def part1(puzzle_input: str):
    presents = [
        sorted([int(n) for n in line.split("x")])
        for line in puzzle_input.splitlines()
    ]
    return sum(3 * l * w + 2 * l * h + 2 * w * h for l, w, h in presents)


def part2(puzzle_input: str):
    presents = [
        sorted([int(n) for n in line.split("x")])
        for line in puzzle_input.splitlines()
    ]
    return sum(l * w * h + 2 * (l + w) for l, w, h in presents)


if __name__ == "__main__":
    with open(".inputs/201502.txt", "r") as input_file:
        puzzle_input = input_file.read()

    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
