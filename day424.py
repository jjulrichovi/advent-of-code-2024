import operator
from pathlib import Path

from aoclib.io import read_lines

# days/day05.py -> inputs/day05.small.txt (small) and inputs/day05.txt (large)
INPUT_DIR = Path(__file__).parent / "inputs"
NAME = Path(__file__).stem
INPUTS = [
    ("small", INPUT_DIR / f"{NAME}.small.txt"),
    ("large", INPUT_DIR / f"{NAME}.txt"),
]

OPS = {
    "AND": operator.and_,
    "OR": operator.or_,
    "XOR": operator.xor,
}

def read_wires_and_gates(lines):
    wires = {}
    gates = []
    for line in lines:
        if ":" in line:
            w, value = line.split(":")
            wires[w.strip()] = int(value.strip())
        elif "->" in line:
            g, o = map(str.strip, line.split("->"))
            i1, op, i2 = map(str.strip, g.split(' '))
            gates.append((i1, i2, op, o))
    return wires, gates


def part1(lines: list[str]) -> int:
    wires, fresh_gates = read_wires_and_gates(lines)
    changed = True
    while changed:
        changed = False
        remaining_gates = []
        for i1, i2, op, o in fresh_gates:
            if i1 in wires and i2 in wires:
                wires[o] = OPS[op](wires[i1], wires[i2])
                changed = True
            else:
                remaining_gates.append((i1, i2, op, o))
        fresh_gates = remaining_gates
    bin =('').join(str(v) 
                   for w, v in 
                   sorted([(w, v) for w, v in wires.items() if w.startswith("z")], 
                          reverse=True))
    print(f"bin: {bin}")
    return int(bin, 2)


def part2(lines: list[str]) -> str:

    # strategy: fix the adder
    
    # https://en.wikipedia.org/wiki/Adder_(electronics)#/media/File:Fulladder.gif
    # p_i = x_i XOR y_i       .. propagate
    # g_i = x_i AND y_i       .. generate
    # s_i = p_i XOR carry_i   .. sum = result_i
    # carry_i+1 = g_i OR (p_i AND carry_i)

    # edge cases first:
    # lowest bit is already correct: y00 XOR x00 -> z00
    # higherst bit is just the carry over from the previous addition
    #              mgw OR bds -> z45 ... not needed as swaps found elsewhere

    def get_gate(op, a, b):
        return gates_set.get((op, frozenset((a, b))))

    def swap_output_wires(a, b):
        for k, o in gates_set.items():
            if o == a:
                gates_set[k] = b
            elif o == b:
                gates_set[k] = a
            # don't atemp to break here - have to check all gates

    def get_bits(x, y, carry):
        p = get_gate("XOR", x, y)
        g = get_gate("AND", x, y)
        s = get_gate("XOR", p, carry)  # the sum, which should be z_i
        t = get_gate("AND", p, carry)
        c_next = get_gate("OR", g, t)
        return p, g, s, t, c_next

    wires, gates = read_wires_and_gates(lines)
    gates_set = {(op, frozenset((a, b))): o for a, b, op, o in gates}
    
    bad_gates = set()
    no_bits = sum(w.startswith("x") for w in wires)
    carry = get_gate('AND', 'x00', 'y00')
    #print(f"z00:{get_gate('XOR', 'x00', 'y00')} carry:{carry}")
    for i in range(1, no_bits):
        x, y, z = f"x{i:02}", f"y{i:02}", f"z{i:02}"   
        p, g, s, t, c_next = get_bits(x, y, carry)
        if s is not None and s != z:
            print(f"DEFECT at bit {i}: p={p} g={g} s={s} t={t} c_next={c_next}")            
            print(f"  FIX: swap {s} and {z}")
            bad_gates.update({s, z})
            swap_output_wires(s, z)
            p, g, s, t, c_next = get_bits(x, y, carry)
        elif s is None and None not in (p, g):
            # x25 XOR y25 -> khg .. p25
            # x25 AND y25 -> tvb .. g25
            # tvb XOR jhd -> z25 .. s25 should take p25  (=khg .. not correct, need to swap khg and tvb) 
            #                                   and carry(=jhd .. correct from previous)
            print(f"DEFECT at bit {i}: p={p} g={g} s={s} t={t} c_next={c_next}")
            print(f"  FIX: swap {p} and {g}")
            bad_gates.update({p, g})
            swap_output_wires(p, g)
            p, g, s, t, c_next = get_bits(x, y, carry)
        print(f"{i:02}: p={p} g={g} c={carry} s={s} t={t} c_next={c_next}")
        carry = c_next
    return ",".join(sorted(bad_gates))


if __name__ == "__main__":
    for label, path in INPUTS:
        if not path.exists():
            continue
        data = read_lines(path)
        print(f"--- {label} ({path.name}) ---")
        print("Part 1:", part1(data))
        print("Part 2:", part2(data))
