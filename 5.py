from pathlib import Path

import numpy as np

import itertools
def octal_rep(input):
    return int(oct(input)[2:])


def delete(input):
    if len(str(input)) <= 1:
        return 0
    return int(str(input)[:-1])


def add_digit(input, n):
    return int(str(input) + str(n))


def multiply(input, n):
    return input * n


def divide(input, n):
    return input // n


def replace_n(input, a, b):
    return int(str(input).replace(str(a), str(b)))

EXAMPLE_INSTRUCTIONS = [
        octal_rep,
        delete,
        lambda x: add_digit(x, 9),
        lambda x: multiply(x, 9),
        lambda x: divide(x, 2),
        lambda x: replace_n(x, 1, 9),
    ]
ACTUAL_INSTRUCTIONS =  [
        octal_rep,
        delete,
        lambda x: add_digit(x, 3),
        lambda x: add_digit(x, 6),
        lambda x: multiply(x, 7),
        lambda x: multiply(x, 9),
        lambda x: divide(x, 3),
        lambda x: replace_n(x, 0, 9),
        lambda x: replace_n(x, 1, 9),
    ]

def main1():
    instructions = ACTUAL_INSTRUCTIONS
    possibilities= set()
    all_operations = itertools.permutations(instructions*3, 3)
    for operations in all_operations:
        number = 0
        for op in operations:
            number = op(number)
        possibilities.add(number)
    print(possibilities)
    print(sum(possibilities))
    


def main2():
    instructions = ACTUAL_INSTRUCTIONS
    possibilities = set()
    to_visit = {0}
    while len(to_visit) > 0:
        number = to_visit.pop()
        for op in instructions:
            new_number = op(number)
            if len(str(new_number)) > 4:
                continue
            if new_number not in possibilities:
                to_visit.add(new_number)
        possibilities.add(number)

    print(possibilities)
    print(sum(possibilities))


if __name__ == "__main__":
    # main1()
    main2()
