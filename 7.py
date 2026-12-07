from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

SHOVEL = "SHOVEL"


@dataclass(frozen=True, kw_only=True)
class RelPoint:
    x: int
    y: int
    name: str


def print_grid(grid):
    for line in grid:
        print(line)


def interpret_line(
    line: str,
    is_at: dict[str, tuple[int, int]],
    is_between: defaultdict[str, set[tuple[str, str]]],
    is_between_edge: defaultdict[str, set[tuple[str, str]]],
    is_relative_to: defaultdict[str, set[RelPoint]],
):
    if "is at" in line:
        name, coords = line.strip().split(" is at ")
        x, y = coords.split(",")
        is_at[name] = (int(x), int(y))
        return
    if "is between" in line:
        name, rel = line.strip().split(" is between ")
        a, b = rel.split(" and ")
        is_between[name].add((a, b))
        is_between_edge[a].add((name, b))
        is_between_edge[b].add((name, a))
        return
    if "is" in line and "from" in line:
        name, _, coords, _, rel = line.strip().split(" ")
        x, y = coords.split(",")
        is_relative_to[name].add(RelPoint(name=rel, x=int(x), y=int(y)))
        is_relative_to[rel].add(RelPoint(name=name, x=-int(x), y=-int(y)))
        return


def load_data() -> tuple[
    defaultdict[str, set[tuple[str, str]]],
    defaultdict[str, set[tuple[str, str]]],
    dict[str, tuple[int, int]],
    defaultdict[str, set[RelPoint]],
]:
    is_between: defaultdict[str, set[tuple[str, str]]] = defaultdict(set)
    is_at: dict[str, tuple[int, int]] = {}
    is_relative_to: defaultdict[str, set[RelPoint]] = defaultdict(set)
    is_between_edge: defaultdict[str, set[tuple[str, str]]] = defaultdict(set)
    txt: str = Path("7.txt").read_text()
    for line in txt.split("\n"):
        if len(line.strip()) == 0:
            continue
        interpret_line(line, is_at, is_between, is_between_edge, is_relative_to)
    return is_between, is_between_edge, is_at, is_relative_to


def main1(shovel: str = SHOVEL):
    is_between, is_between_edge, is_at, is_relative_to = load_data()
    print(f"{is_between=}")
    print(f"{is_between_edge=}")
    print(f"{is_at=}")
    print(f"{is_relative_to=}")
    to_visit = {shovel}
    visited = set()
    while True:
        if shovel in is_at:
            print(f"{is_at[shovel]=}")
            return
        looking_for = to_visit.pop()
        visited.add(looking_for)
        if looking_for in is_at:
            # Go back and re-calculate the previous ones
            to_visit |= {c.name for c in is_relative_to[looking_for]}
            to_visit |= {a for a, _ in is_between_edge[looking_for]}
            to_visit |= {b for _, b in is_between_edge[looking_for]}
            to_visit |= {a for a, _ in is_between[looking_for]}
            to_visit |= {b for _, b in is_between[looking_for]}
            continue
        next_to_visit: set[str] = set()

        for relative in is_relative_to[looking_for]:
            if relative.name in is_at:
                is_at[looking_for] = (
                    is_at[relative.name][0] + relative.x,
                    is_at[relative.name][1] + relative.y,
                )
            else:
                next_to_visit.add(relative.name)

        for a, b in is_between[looking_for]:
            if a in is_at and b in is_at:
                is_at[looking_for] = (
                    (is_at[a][0] + is_at[b][0]) // 2,
                    (is_at[a][1] + is_at[b][1]) // 2,
                )
            else:
                next_to_visit.add(a)
                next_to_visit.add(b)
        for middle, other_edge in is_between_edge[looking_for]:
            if middle in is_at and other_edge in is_at:
                is_at[looking_for] = (
                    2 * is_at[middle][0] - is_at[other_edge][0],
                    2 * is_at[middle][1] - is_at[other_edge][1],
                )
            else:
                next_to_visit.add(middle)
                next_to_visit.add(other_edge)

        if looking_for in is_at:
            print(f"Found {looking_for} at {is_at[looking_for]}")
            to_visit |= next_to_visit
        else:
            to_visit |= next_to_visit - visited - set(is_at.keys())

        # print(f"To visit: {to_visit}")


def main2():
    main1("X")


if __name__ == "__main__":
    # main1()
    main2()
