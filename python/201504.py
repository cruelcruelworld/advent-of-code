import hashlib


def part1(puzzle_input: str):
    i = 1
    while True:
        hash = hashlib.md5()
        hash.update(f"{puzzle_input}{i}".encode())
        if hash.hexdigest().startswith("00000"):
            return i
        i += 1


def part2(puzzle_input: str):
    i = 1
    while True:
        hash = hashlib.md5()
        hash.update(f"{puzzle_input}{i}".encode())
        if hash.hexdigest().startswith("000000"):
            return i
        i += 1


if __name__ == "__main__":
    with open(".inputs/201504.txt", "r") as input_file:
        puzzle_input = input_file.read()

    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
