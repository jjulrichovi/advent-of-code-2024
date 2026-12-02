from pathlib import Path
from collections import deque
from aoclib.grid import DIRS4
from heapq import heappop, heappush
from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]

DIR_PAD = {
                 '^': (1, 0), 'A': (2, 0),
    '<': (0, 1), 'v': (1, 1), '>': (2, 1),
}

NUM_PAD = {
    '7': (0, 0), '8': (1, 0), '9': (2, 0),
    '4': (0, 1), '5': (1, 1), '6': (2, 1),
    '1': (0, 2), '2': (1, 2), '3': (2, 2),
                 '0': (1, 3), 'A': (2, 3)
}

MOVE_COMMAND = {
    ( 0, -1): '^',
    ( 1,  0): '>',
    ( 0,  1): 'v',
    (-1,  0): '<'
}

def human_pad_costs(pad):
    return {(f, t): 1 for f in pad for t in pad}


def robot_pad_costs(pad, prev_costs):
    costs = {}

    for key_from, xy_from in pad.items():
        dists = {(xy_from, "A"): 0}
        q = [(0, xy_from, "A")]  # prio for dijkstra

        while q:
            cost, (x, y), prev_cmd = heappop(q)
            if cost > dists[((x, y), prev_cmd)]:
                continue

            for (dx, dy), cmd in MOVE_COMMAND.items():
                next_xy = (x + dx, y + dy)
                if next_xy not in pad.values():
                    continue

                next_cost = cost + prev_costs[(prev_cmd, cmd)]
                if next_cost < dists.get((next_xy, cmd), float("inf")):
                    dists[(next_xy, cmd)] = next_cost
                    heappush(q, (next_cost, next_xy, cmd))

        for key_to, target_xy in pad.items():
            costs[(key_from, key_to)] = min(
                d + prev_costs[(last_cmd, "A")]        # need to press 'A' after moved to the target key
                for (xy, last_cmd), d in dists.items() # d .. the actual costs
                if xy == target_xy
            )

    return costs

def part1(lines: list[str]) -> int:
    cost = human_pad_costs(DIR_PAD)
    cost = robot_pad_costs(DIR_PAD, cost)
    cost = robot_pad_costs(DIR_PAD, cost)
    cost = robot_pad_costs(NUM_PAD, cost)

    total_cost = 0
    for code in lines:
        code_cost = 0
        c1 = 'A'
        for c2 in code:
            #print(f"Cost from {c1} to {c2}: {cost[(c1, c2)]}")
            code_cost += cost[(c1, c2)]
            c1 = c2
        print(f"Total cost for code {code}: {code_cost}")
        total_cost += code_cost*int(code[:-1])

    return total_cost


def part2(lines: list[str]) -> int:
    cost = human_pad_costs(DIR_PAD)
    for i in range(25):
        cost = robot_pad_costs(DIR_PAD, cost)
    cost = robot_pad_costs(NUM_PAD, cost)

    total_cost = 0
    for code in lines:
        code_cost = 0
        c1 = 'A'
        for c2 in code:
            #print(f"Cost from {c1} to {c2}: {cost[(c1, c2)]}")
            code_cost += cost[(c1, c2)]
            c1 = c2
        print(f"Total cost for code {code}: {code_cost}")
        total_cost += code_cost*int(code[:-1])

    return total_cost
    
if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))