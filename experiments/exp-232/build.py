"""Prioritize a full retained final mask across alternative shared-control bases."""
import random
import hashlib
from collections import Counter
import json
import sys
from importlib import import_module
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
prev = import_module("experiments.exp-229.build")
p, a, base = prev.p, prev.a, prev.base


def candidates(g, out):
    # Rank by the number of outputs that can avoid the first parity.
    for indices in combinations(range(74, 82), 5):
        gates, values = a.reorder(g, out, indices)
        for m in range(1, 32):
            active = list(a.bits(m))
            if len({gates[77+i][2] for i in active}) != 1:
                continue
            cover = sum(not ((x >> 124 & m).bit_count() % 2 or (y >> 124 & m).bit_count() % 2)
                        for _, x, y, _ in gates[82:])
            if cover >= 41:
                yield cover, indices, m


stats = {}

def plan(g, out, k):
    if k not in (2, 4):
        return prev.plan(g, out, k)
    counts = stats[k] = dict(trials=0, solvable=0, repaired=0, stalled_after=Counter())
    def stalled(depth):
        counts["stalled_after"][depth] += 1

    rng = random.Random(232+k)
    allowed = a.CACHE | 2047
    for cover, indices, parity in sorted(candidates(g, out), reverse=True):
        active = list(a.bits(parity))
        gates, values = base.change_basis(*a.reorder(g, out, indices), active)
        required = [p.substitute(v) for _, x, y, _ in gates[77:82] for v in (x, y)]
        items = [(j, p.substitute(x), p.substitute(y))
                 for j, (_, x, y, _) in enumerate(gates[82:], 82)]
        free, rest = a.batch(items, required, 0, 200)
        _, state = p.evaluate(gates, values, 82)

        def fit(group, domain):
            return base.solve(required + [v for _, x, y in group for v in (x, y)], domain)

        # A column can disturb earlier controls after their last use.
        # It must preserve its own controls and all subsequent ones.
        def final_map(group):
            operands = [v for _, x, y in group for v in (x, y)]
            result = []
            for i in reversed(range(5)):
                rows = [(v & a.CACHE) | ((v >> i) & (1 << 124))
                        for v in operands + required[2*i:]]
                solution = base.solve(rows, a.CACHE)
                if solution is None:
                    return None
                result.append(solution[0])
            return result[::-1]

        for trial in range(240):
            counts['trials'] += 1
            rng.shuffle(rest)
            first, left = a.batch(rest, required, 31 ^ (1 << active[0]), 45, allowed)
            mid, last = a.batch(left, required, 31, 45, allowed)
            if len(last) > 40:
                continue
            end = final_map(last)
            if end is None:
                continue
            counts['solvable'] += 1
            if prev.schedule(state, end, on_stall=stalled) is None:
                continue
            counts['repaired'] += 1
            maps = [[0]*5, fit(first, allowed), fit(mid, allowed), end]
            cost = sum(x != y for old, new in zip(maps, maps[1:]) for x, y in zip(old, new))
            return (cost, [free, first, mid, last], maps, 47,
                    {"parsed": (gates, values), "cleanup": prev.cleanup},
                    {"omitted": indices, "basis_mask": parity, "trial": trial, "keep": 31})
    return prev.plan(g, out, k)


if __name__ == "__main__":
    a.compiler.main(HERE, "exp-231", plan)
    members = json.loads((HERE.parent / "exp-231/package.json").read_text())["members"]
    matched = [name for name, spec in members.items() if name.startswith("dfthcsos/")
               and hashlib.sha256((HERE / "out" / name).read_bytes()).hexdigest() == spec["expected_sha256"]]
    stats["unchanged_chemistry_members"] = len(matched)
    print(stats)
    (HERE / "stats.json").write_text(json.dumps(stats, indent=2)+"\n")
