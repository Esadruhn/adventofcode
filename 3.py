from pathlib import Path

import numpy as np


def print_grid(grid):
    for line in grid:
        print(line)


def text_to_grid(input: str):
    grid = []
    for line in input.split("\n"):
        if len(line.strip()) == 0:
            continue
        grid.append([c for c in line])
    return np.array(grid)


def n_squares(grid: np.array):
    if len(grid) <= 1:
        return 0
    n = len(grid)

    return (
        1
        if grid[0][0] == grid[0][n - 1] == grid[n - 1][0] == grid[n - 1][n - 1] == "#"
        else 0
    ) + (
        n_squares(grid[: n - 1, : n - 1])
        + n_squares(grid[1:n, 1:n])
        + n_squares(grid[1:n, : n - 1])
        + n_squares(grid[: n - 1, 1:n])
    )


def main_1():
    grid = text_to_grid(Path("3.txt").read_text())
    # print_grid(grid)
    print(n_squares(grid))


def main_2():
    pass


if __name__ == "__main__":
    main_1()
    main_2()
