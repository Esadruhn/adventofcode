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


def is_equal_between(is_equal, is_between, is_between_edge):
    edge_to_middle: defaultdict[tuple[str, str], set[str]] = defaultdict(set)
    for middle, edges in is_between.items():
        for a, b in edges:
            coords = tuple(sorted((a, b)))
            for equal_middle in edge_to_middle[coords]:
                is_equal[equal_middle].add(middle)
            is_equal[middle] |= edge_to_middle[coords]
            edge_to_middle[coords].add(middle)

    reversed_edge = defaultdict(set)
    for edge, v in is_between_edge.items():
        for middle, b in v:
            edge_key = (middle, b)
            for equal_middle in reversed_edge[edge_key]:
                is_equal[equal_middle].add(middle)
            is_equal[edge] |= reversed_edge[edge_key]
            reversed_edge[edge_key].add(edge)


def is_equal_at(is_equal, is_at):
    reversed = defaultdict(set)
    for node, coords in is_at.items():
        is_equal[node] |= reversed[coords]
        for d in reversed[coords]:
            is_equal[d].add(node)
        reversed[coords].add(node)


def propagate_duplicates(is_equal, is_at, is_between, is_between_edge, is_relative_to):
    for k, duplicates in is_equal.items():
        if k in is_at is not None:
            for d in duplicates:
                is_at[d] = is_at[k]
        for dup in duplicates:
            is_between[k] |= is_between[dup]
            is_between_edge[k] |= is_between_edge[dup]
            is_relative_to[k] |= is_relative_to[dup]


def main1(shovel: str):
    is_between, is_between_edge, is_at, is_relative_to = load_data()

    # Deduplication, minimal effort
    is_equal: defaultdict[str, set[str]] = defaultdict(set)
    is_equal_between(is_equal, is_between, is_between_edge)
    is_equal_at(is_equal, is_at)
    propagate_duplicates(is_equal, is_at, is_between, is_between_edge, is_relative_to)

    to_visit: list[str] = [shovel]
    visited = set()
    tree = defaultdict(set)
    while True:
        if shovel in is_at:
            print(f"{shovel} is at {is_at[shovel]}")
            return
        looking_for = to_visit.pop()
        next_to_visit: set[str] = set()
        if looking_for in is_at:
            # Go back and re-calculate the previous ones
            is_equal_at(is_equal, is_at)
            for duplicate in is_equal[looking_for]:
                is_at[duplicate] = is_at[looking_for]
            to_visit.extend(list(tree[looking_for]))
            print(f"{looking_for} is at {is_at[looking_for]}: backtracking {to_visit}")
            continue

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
            if a not in is_at:
                next_to_visit.add(a)
            if b not in is_at:
                next_to_visit.add(b)
        for middle, other_edge in is_between_edge[looking_for]:
            if middle in is_at and other_edge in is_at:
                is_at[looking_for] = (
                    2 * is_at[middle][0] - is_at[other_edge][0],
                    2 * is_at[middle][1] - is_at[other_edge][1],
                )
            if middle not in is_at:
                next_to_visit.add(middle)
            if other_edge not in is_at:
                next_to_visit.add(other_edge)

        if looking_for in is_at:
            is_equal_at(is_equal, is_at)
            for duplicate in is_equal[looking_for]:
                is_at[duplicate] = is_at[looking_for]
            to_visit.extend(list(tree[looking_for]))
            print(
                f"{looking_for} is found at {is_at[looking_for]}: backtracking {to_visit}"
            )
        else:
            for duplicate in is_equal[looking_for] | {looking_for}:
                visited.add(duplicate)
                # next_to_visit |= {
                #     c.name for c in is_relative_to[duplicate] if c not in is_at
                # }
                # next_to_visit |= {
                #     a for a, _ in is_between_edge[duplicate] if a not in is_at
                # }
                # next_to_visit |= {
                #     b for _, b in is_between_edge[duplicate] if b not in is_at
                # }
                # next_to_visit |= {a for a, _ in is_between[duplicate] if a not in is_at}
                # next_to_visit |= {b for _, b in is_between[duplicate] if b not in is_at}
            for n in next_to_visit:
                if len(tree[n]) == 0 and n not in visited:
                    tree[n].add(looking_for)
            to_visit.extend(
                [n for n in next_to_visit if n not in to_visit and n not in visited]
            )
            print(
                f"Did not find {looking_for}, next to visit {next_to_visit}: {to_visit}"
            )
            # to_visit |= next_to_visit - set(is_at.keys())
        # print(f"To visit: {to_visit}")


def main2():
    main1("X")


if __name__ == "__main__":
    # main1("SHOVEL")
    main2()
