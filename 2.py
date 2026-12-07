from collections import Counter
from pathlib import Path

# path = ["r", "o", "y", "g", "b", "v"]
path = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def dist_letter(a, b):
    if path[b] > path[a]:
        return path[b] - path[a]
    else:
        return path[b] - path[a] + 6


def main_1():
    program = Path("z.txt").read_text()
    print(program)
    len_p = 0
    pos = "r"
    for letter in program:
        len_p += dist_letter(letter, pos)
        # if path[letter] > path[pos]:
        #     len_p += path[letter] - path[pos]
        # else:
        #     len_p += path[letter] - path[pos] + 6
        print(f"{pos} - {letter} - {len_p}")
        pos = letter
    print(len_p)


def main():
    program = Path("z.txt").read_text()
    print(program)
    c = Counter(program)
    print(c)
    next_letter = "r"
    prev_letter = "r"
    visited = set()
    len_p = 0
    while True:
        visited.add(next_letter)
        print(
            f"{prev_letter=} {next_letter=} {c[next_letter]=} {dist_letter(prev_letter, next_letter)}"
        )
        len_p += dist_letter(prev_letter, next_letter)
        c[next_letter] -= 1
        max_dist = 0

        current_letter = next_letter
        for letter in path:
            if c[letter] == 0:
                continue
            dist = dist_letter(prev_letter, b=letter)
            print(f"Distance from {prev_letter} to {letter} = {dist}")
            if dist > max_dist:
                next_letter = letter
                max_dist = dist
        prev_letter = current_letter
        if max_dist == 0:
            break
    print(len_p)


if __name__ == "__main__":
    main()
