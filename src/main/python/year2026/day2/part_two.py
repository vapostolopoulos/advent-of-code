from year2026.day2.part_one import part_one


def part_two(inp: str) -> int:
    r, o, y, g, b, v = 0, 0, 0, 0, 0, 0

    for char in inp:
        match char:
            case "r":
                r += 1
            case "o":
                o += 1
            case "y":
                y += 1
            case "g":
                g += 1
            case "b":
                b += 1
            case "v":
                v += 1

    rearranged_input: str = "r" * r + "v" * v + "b" * b + "g" * g + "y" * y + "o" * o
    return part_one(rearranged_input)
