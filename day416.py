import heapq
from pathlib import Path

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]

DIRECTIONS = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # E, S, W, N

def find(what, maze):
    return next((x, y) for y, row in enumerate(maze) for x, (c, _) in enumerate(row) if c == what)

def part1(lines: list[str]) -> int:
    maze = [[(c, [None]*4 if c != "#" else None) for c in line] for line in lines] # need cost from all directions
    sx, sy = find("S", maze)
    ex, ey = find("E", maze)
    queue = [(0, sx, sy, 0)]  # cost (as first because of prio queue), x, y, direction - the reindeer starts facing east
    while queue:
        c, x, y, d = heapq.heappop(queue)
        dist = maze[y][x][1]
        if dist[d] is not None:  # already reached with a cheaper or equal cost
            continue
        dist[d] = c
        if (x, y) == (ex, ey):
            return c
        dx, dy = DIRECTIONS[d]
        if maze[y + dy][x + dx][0] != "#":
            heapq.heappush(queue, (c + 1, x + dx, y + dy, d)) # try same diretion first
        heapq.heappush(queue, (c + 1000, x, y, (d + 1)%4)) # turn right
        heapq.heappush(queue, (c + 1000, x, y, (d - 1)%4)) # turn left
    return -1


def part2(lines: list[str]) -> int:
    maze = [[(c, [None]*4 if c != "#" else None) for c in line] for line in lines] # need cost from all directions
    sx, sy = find("S", maze)
    ex, ey = find("E", maze)
    parents = {}
    best = None
    queue = [(0, sx, sy, 0, None)]  # cost (as first because of prio queue), x, y, direction, parent state
    while queue:
        c, x, y, d, p = heapq.heappop(queue)
        if best is not None and c > best:  # all cheapest paths are done
            break
        dist = maze[y][x][1]
        if dist[d] is not None:
            if dist[d] == c and p:  # another equally cheap way to get here
                parents[(x, y, d)].append(p)
            continue
        dist[d] = c
        parents[(x, y, d)] = [p] if p else []
        if (x, y) == (ex, ey):
            best = c
            continue
        dx, dy = DIRECTIONS[d]
        if maze[y + dy][x + dx][0] != "#":
            heapq.heappush(queue, (c + 1, x + dx, y + dy, d, (x, y, d))) # try same diretion first
        heapq.heappush(queue, (c + 1000, x, y, (d + 1)%4, (x, y, d))) # turn right
        heapq.heappush(queue, (c + 1000, x, y, (d - 1)%4, (x, y, d))) # turn left
    # walk back from the end over all parents and collect the tiles
    stack = [(ex, ey, d) for d in range(4) if maze[ey][ex][1][d] == best]
    seen = set(stack)
    while stack:
        state = stack.pop()
        for p in parents[state]:
            if p not in seen:
                seen.add(p)
                stack.append(p)
    return len({(x, y) for x, y, _ in seen})


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
