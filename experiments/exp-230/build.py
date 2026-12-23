"""Search first-batch parity and constrain the final low-address products."""
from importlib import import_module
from pathlib import Path
import sys
import random
from itertools import combinations

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
prev = import_module("experiments.exp-229.build")
p, a = prev.p, prev.a
base = prev.base


def plan(g, out, k):
    original = prev.plan(g, out, k)
    if original[0] <= 14:
        return original
    rng = random.Random(230 + k)
    allowed = a.CACHE | 2047
    best = original
    for indices in combinations(range(74, 82), 5):
        reordered, values = a.reorder(g, out, indices)
        masks = [(x >> 124, y >> 124) for _, x, y, _ in reordered[82:]]
        def coverage(m):
            return sum(not ((x & m).bit_count() % 2 or (y & m).bit_count() % 2)
                       for x, y in masks)

        for m in sorted(range(1, 32), key=coverage, reverse=True):
            if coverage(m) < len(masks) - 86:
                break
            active = list(a.bits(m))
            if len({reordered[77+i][2] for i in active}) != 1:
                continue
            gates, outputs = base.change_basis(reordered, values, active)
            _, state = p.evaluate(gates, outputs, 82)
            required = [p.substitute(v) for _, x, y, _ in gates[77:82] for v in (x, y)]
            items = [(j, p.substitute(x), p.substitute(y))
                     for j, (_, x, y, _) in enumerate(gates[82:], 82)]
            free, rest = a.batch(items, required, 0, 200)
            def fit(group, domain):
                return base.solve(required + [v for _, x, y in group for v in (x, y)], domain)
            for trial in range(36):
                rng.shuffle(rest)
                first, left = a.batch(rest, required, 31 ^ (1 << active[0]), 45, allowed)
                if len(left) > 85:
                    continue
                mid, last = a.batch(left, required, 31, 45, allowed)
                end = None
                for domain in (a.CACHE & ~((1 << 53)-1), a.CACHE & ~((1 << 47)-1), a.CACHE):
                    end = fit(last, domain)
                    if end is not None:
                        break
                if end is None:
                    continue
                for keep in (31, 30, 29, 27, 23, 15):
                    if 19 - keep.bit_count() >= best[0]:
                        break
                    terminal = [v if keep >> i & 1 else 0 for i, v in enumerate(end)]
                    steps = prev.schedule(state, terminal)
                    if steps is None:
                        continue
                    maps = [[0]*5, fit(first, allowed), fit(mid, allowed), end, terminal]
                    cost = sum(x != y for old, new in zip(maps, maps[1:]) for x, y in zip(old, new))
                    best = (cost, [free, first, mid, last, []], maps, 47,
                            {"parsed": (gates, outputs), "cleanup": prev.cleanup},
                            {"basis_mask": m, "trial": trial, "keep": keep, "domain": hex(domain), "omitted": indices})
                    if cost <= 14:
                        return best
                    break
    return best


if __name__ == "__main__":
    a.compiler.main(HERE, "exp-229", plan)
