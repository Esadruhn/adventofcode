from pathlib import Path

import numpy as np

COLORS = {"r", "g", "b", "o", "y", "v"}
SPECIAL = "?"


def print_grid(grid):
    for line in grid:
        print(line)


def load_data() -> list[list[str]]:
    txt = Path("4.txt").read_text()
    grid = []
    for line in txt.split("\n"):
        if len(line.strip()) == 0 or line.strip().startswith("--"):
            continue
        grid.append([c for c in line])
    return grid


def check_pattern(input, pattern):
    for idx, c in enumerate(input):
        if c == SPECIAL or c == pattern[idx % len(pattern)]:
            continue
        if pattern[idx % len(pattern)] == SPECIAL:
            pattern[idx % len(pattern)] = c
            continue
        return False
    return True


def detect_pattern_2(input):
    for idx in range(1, len(input)):
        pattern = input[:idx]
        if check_pattern(input, pattern):
            print(pattern)
            return len(pattern)
    return len(input)


def main1():
    grid = load_data()
    sum_result = 0
    for input in grid:
        result = detect_pattern_2(input)
        # print(f"{''.join(input)} - {result=}")
        sum_result += result
    print(sum_result)


def main2():
    pass


if __name__ == "__main__":
    main1()
    main2()
