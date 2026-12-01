def part_two(strings: list[str]) -> int:
    d: dict[str, int] = {}
    for i in strings:
        d[i] = 0
    for i in strings:
        d[i] += 1
    vals: list[int] = []
    visited: set[str] = set()
    for i in range(3):
        min_val = float("+inf")
        for key, val in d.items():
            if val < min_val and key not in visited:
                min_val = val
        for key, val in d.items():
            if val == min_val and key not in visited:
                vals.append(int(key))
                visited.add(key)

    return vals[0] * vals[1] * vals[2]
