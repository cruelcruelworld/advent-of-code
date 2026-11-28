import re


def part1(puzzle_input: str):
    strings = puzzle_input.splitlines()

    def isNice(string: str) -> bool:
        return (
            len(re.findall(r"[aeiou]", string)) >= 3
            and len(re.findall(r"(\w)\1", string)) > 0
            and len(re.findall(r"ab|cd|pq|xy", string)) == 0
        )

    return sum(1 for string in strings if isNice(string))


def part2(puzzle_input: str):
    strings = puzzle_input.splitlines()

    def isNice(string: str) -> bool:
        return (
            len(re.findall(r"(\w\w).*\1", string)) > 0
            and len(re.findall(r"(\w)\w\1", string)) > 0
        )

    return sum(1 for string in strings if isNice(string))


if __name__ == "__main__":
    with open(".inputs/201505.txt", "r") as input_file:
        puzzle_input = input_file.read()

    print("Part 1:", part1(puzzle_input))
    print("Part 2:", part2(puzzle_input))
