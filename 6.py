from collections import defaultdict
from pathlib import Path


def load_data():
    txt = Path("6.txt").read_text()
    grid = defaultdict(set)
    for line in txt.split("\n"):
        if len(line.strip()) == 0:
            continue
        ids = line.split("-")
        incoming = int(ids[0])
        out = {int(c) for c in ids[1].split(",")}
        grid[incoming] |= out
        for c in out:
            grid[c].add(incoming)
    return grid


def main1():
    grid = load_data()
    # print(grid)
    corners = {c for c in grid if len(grid[c]) == 2}
    borders = {c for c in grid if len(grid[c]) == 3}
    visited = set()
    current_layer = corners
    next_layer = borders
    while len(next_layer) > 1:
        next_layer = set()
        for c in current_layer:
            next_layer |= grid[c] - visited
        visited |= current_layer
        current_layer = next_layer.copy()

    print(next_layer)


EXAMPLE_COORDINATES = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20),
}
EXAMPLE_ID_TO_FIND = 7
ACTUAL_COORDINATES = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
ID_TO_FIND = 2026


def main2():
    coordinates = ACTUAL_COORDINATES
    id_to_find = ID_TO_FIND

    grid = load_data()
    grid_coordinates = defaultdict(set)
    sure_coordinates = {v: k for k, v in coordinates.items()}
    for known in coordinates:
        grid_coordinates[known] = {coordinates[known]}
    print(grid_coordinates)

    to_visit = set(coordinates.keys())

    while len(to_visit) > 0:
        known = to_visit.pop()
        # print(f"Visiting {known}, to visit: {to_visit}")
        for c in grid[known]:
            new_coordinates = set()
            for h, w in grid_coordinates[known]:
                new_coordinates |= {
                    (h + 1, w),
                    (h, w + 1),
                    (h - 1, w),
                    (h, w - 1),
                }

            # Remove already taken coords
            for coord, node in sure_coordinates:
                if coord in new_coordinates and node != c:
                    new_coordinates.remove(coord)

            if len(grid_coordinates[c]) != 0:
                new_coordinates &= grid_coordinates[c]

            if new_coordinates != grid_coordinates[c]:
                to_visit.add(c)
                # print(f"New coordinates for {c}: {new_coordinates}")

            grid_coordinates[c] = new_coordinates
            if len(grid_coordinates[c]) == 1:
                sure_coordinates[next(iter(grid_coordinates[c]))] = c

            if c == id_to_find:
                print(f"{id_to_find=}: {grid_coordinates[id_to_find]}")
            if c == id_to_find and len(grid_coordinates[c]) == 1:
                print(f"{id_to_find=}: {grid_coordinates[id_to_find]}")
                return
    print(f"{id_to_find=}: {grid_coordinates[id_to_find]}")


if __name__ == "__main__":
    # main1()
    main2()
