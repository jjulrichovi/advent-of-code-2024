from pathlib import Path

from aoclib.grid import DIRS4
from aoclib.io import read_lines

# days/day410.py (2024 day 10) -> inputs/day410.small.txt (small) and inputs/day410.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]


def part1(lines: list[str]) -> int:
    m = [[int(c) for c in line.strip()] for line in lines]
    #[print(row) for row in m]
    
    def find_path_to_peak(y, x, map, reachable_peaks):
        max_y, max_x = len(map), len(map[0])
        if map[y][x] == 9: # peak
            reachable_peaks.add((y, x))
        for dir in DIRS4:
            ny, nx = y + dir[0], x + dir[1]
            if ny < 0 or ny >= max_y or nx < 0 or nx >= max_x:
                continue
            elif map[ny][nx] == map[y][x] + 1: # can move to higher elevation
                find_path_to_peak(ny, nx, map, reachable_peaks)
                
    sum_trainhead_scores = 0
    for y in range(len(m)):
        for x in range(len(m[0])):
            if m[y][x] == 0: # trailhead
                reachable_peaks = set()
                find_path_to_peak(y, x, m, reachable_peaks)
                #print(f"Trailhead at ({y}, {x}) has score {len(reachable_peaks)} and can reach peaks: {reachable_peaks}")
                sum_trainhead_scores += len(reachable_peaks)
    return sum_trainhead_scores


def part2(lines: list[str]) -> int:
    m = [[int(c) for c in line.strip()] for line in lines]
    #[print(row) for row in m]
    
    def find_paths_to_peak(y, x, map, path, paths_to_peaks):
        max_y, max_x = len(map), len(map[0])
        if map[y][x] == 9: # peak
            paths_to_peaks.append(path + [(y, x)])
        for dir in DIRS4:
            ny, nx = y + dir[0], x + dir[1]
            if ny < 0 or ny >= max_y or nx < 0 or nx >= max_x:
                continue
            elif map[ny][nx] == map[y][x] + 1: # can move to higher elevation
                find_paths_to_peak(ny, nx, map, path + [(y, x)], paths_to_peaks)
                
    sum_trainhead_scores = 0
    for y in range(len(m)):
        for x in range(len(m[0])):
            if m[y][x] == 0: # trailhead
                paths_to_peaks = []
                find_paths_to_peak(y, x, m, [], paths_to_peaks)
                sum_trainhead_scores += len(paths_to_peaks)
    return sum_trainhead_scores


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        #print("Part 1:", part1(data))
        print("Part 2:", part2(data))
