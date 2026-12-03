def part_one(inp: list[str]) -> int:
    squares: int = 0
    rows, cols = len(inp), len(inp[0])
    for i in range(rows):
        for j in range(cols):
            if inp[i][j] == '#':
                for k in range(1, min(rows, cols)):
                    if i + k > rows - 1 or j + k > cols - 1:
                        break
                    if inp[i + k][j] == '#' and inp[i][j + k] == '#' and inp[i + k][j + k] == '#':
                        squares += 1

    return squares
