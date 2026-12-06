from pathlib import Path

import numpy as np


def print_grid(grid):
    for line in grid:
        print(line)


def load_data():
    txt = Path("3.txt").read_text()
    grids = []
    grid = []
    for line in txt.split("\n"):
        if len(line.strip()) == 0:
            if len(grid) > 0:
                grids.append(np.array(grid))
                grid = []
            continue
        grid.append([c for c in line])
    if len(grid) > 0:
        grids.append(np.array(grid))
    return grids


def count_squares(grid):
    n = len(grid)
    if n <= 1:
        return 0
    result = 0
    for i in range(1, n):
        for h in range(n - i):
            for w in range(n - i):
                grid_contains = (
                    grid[h, w] == "#"
                    and grid[h, w + i] == "#"
                    and grid[h + i, w] == "#"
                    and grid[h + i, w + i] == "#"
                )
                result += 1 if grid_contains else 0
    return result


def count_squares_rotated(grid):
    n = len(grid)
    if n <= 1:
        return 0
    result = 0
    for r in range(0, n):
        for i in range(1, n):
            for h in range(n - i - r):
                for w in range(r, n - i):
                    A = grid[h, w]
                    B = grid[h + r, w + i]
                    C = grid[h + i, w - r]
                    D = grid[h + i + r, w + i - r]
                    grid_contains = A == "#" and B == "#" and C == "#" and D == "#"
                    # print(f"len square {i=},{h=},{w=},{r=}")
                    # print(f"{A=},{B=},{C=},{D=}")

                    result += 1 if grid_contains else 0
    return result


def main1():
    grids = load_data()
    for grid in grids:
        print_grid(grid)
        print(count_squares(grid))


def main2():
    grids = load_data()
    for grid in grids:
        # print_grid(grid)
        print(count_squares_rotated(grid))


if __name__ == "__main__":
    # main1()
    main2()
