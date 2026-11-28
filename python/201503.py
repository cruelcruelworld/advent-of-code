def move(x: int, y: int, dir: str) -> tuple[int, int]:
    if dir == ">":
        x += 1
    elif dir == "<":
        x -= 1
    elif dir == "^":
        y += 1
    elif dir == "v":
        y -= 1

    return x, y


def deliver(houses: dict[str, int], x: int, y: int) -> None:
    key = f"{x}:{y}"
    if key in houses:
        houses[key] += 1
    else:
        houses[key] = 1


def part1(puzzle_input: str):
    x = y = 0
    houses = {"0:0": 1}

    for ch in puzzle_input:
        x, y = move(x, y, ch)
        deliver(houses, x, y)

    return sum([1 for v in houses.values() if v >= 1])


def part2(puzzle_input: str):
    x = y = rx = ry = 0
    houses = {"0:0": 2}
    robo = False

    for ch in puzzle_input:
        if robo:
            rx, ry = move(rx, ry, ch)
            deliver(houses, rx, ry)
        else:
            x, y = move(x, y, ch)
            deliver(houses, x, y)

        robo = not robo

    return sum([1 for v in houses.values() if v >= 1])


if __name__ == "__main__":
    with open(".inputs/201503.txt", "r") as input_file:
        puzzle_input = input_file.read()

    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
