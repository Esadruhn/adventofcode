from pathlib import Path

import numpy as np


def print_grid(grid):
    for line in grid:
        print(line)


def load_data():
    txt = Path("3.txt").read_text()
    grid = []
    for line in txt.split("\n"):
        if len(line.strip()) == 0:
            continue
        grid.append([c for c in line])
    return np.array(grid)


def main1():
    grid = load_data()
    print_grid(grid)


def main2():
    pass


if __name__ == "__main__":
    main1()
    main2()
