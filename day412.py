from pathlib import Path

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def part1(lines: list[str]) -> int:
    max_y, max_x = len(lines), len(lines[0])
    visited = [[False] * max_x for _ in range(max_y)]
    dirs = [(-1, 0), (0, -1), (1, 0), (0, 1)]
    
    def visit_region(x, y):
        visited[y][x] = True
        r, size, fences = lines[y][x], 1, 0
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if nx < 0 or nx >= max_x or ny < 0 or ny >= max_y or lines[ny][nx] != r:
                fences += 1
            elif not visited[ny][nx]:
                size_delta, fences_delta = visit_region(nx, ny)
                size += size_delta
                fences += fences_delta
        return size, fences
    
    sum_price = 0
    for y in range(max_y):
        for x in range(max_x):
            if not visited[y][x]:
                r = lines[y][x]
                size, fences = visit_region(x, y)
                #print(f"Region {r} identified by ({x}, {y}): size={size}, fences={fences} prince={size*fences}")
                sum_price += size * fences
    return sum_price

def part2(lines: list[str]) -> int:
    max_y, max_x = len(lines), len(lines[0])
    visited = [[False] * max_x for _ in range(max_y)]
    dirs = [(-1, 0), (0, -1), (1, 0), (0, 1)]

    def same_region(x, y, r):
        return 0 <= x < max_x and 0 <= y < max_y and lines[y][x] == r

    def corners(x, y, r):
        count = 0
        for i in range(4):
            dx1, dy1 = dirs[i]
            dx2, dy2 = dirs[(i + 1) % 4]
            a = same_region(x + dx1, y + dy1, r)
            b = same_region(x + dx2, y + dy2, r)
            diag = same_region(x + dx1 + dx2, y + dy1 + dy2, r)
            if (not a and not b) or (a and b and not diag): # ourter or inner corner
                count += 1
        return count

    def visit_region(x, y):
        visited[y][x] = True
        r, size, sides = lines[y][x], 1, corners(x, y, lines[y][x])
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if same_region(nx, ny, r) and not visited[ny][nx]:
                size_delta, sides_delta = visit_region(nx, ny)
                size += size_delta
                sides += sides_delta
        return size, sides

    sum_price = 0
    for y in range(max_y):
        for x in range(max_x):
            if not visited[y][x]:
                size, sides = visit_region(x, y)
                sum_price += size * sides
    return sum_price


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
