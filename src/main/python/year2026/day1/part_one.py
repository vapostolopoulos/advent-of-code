from math import prod
from typing import Counter


def part_one(strings: list[str]) -> int:
    d: dict[str, int] = {}
    for i in strings:
        d[i] = 0
    for i in strings:
        d[i] += 1
    vals: list[int] = []
    visited: set[str] = set()
    for i in range(3):
        max_val = float("-inf")
        for key, val in d.items():
            if val > max_val and key not in visited:
                max_val = val
        for key, val in d.items():
            if val == max_val and key not in visited:
                vals.append(int(key))
                visited.add(key)

    return vals[0] * vals[1] * vals[2]


def part_one_better(strings: list[str]) -> int:
    return prod(int(key) for key, _ in Counter(strings).most_common(3))
