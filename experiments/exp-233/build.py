"""Reserve early products while packing the final batch before the middle."""
import json
import random
import sys
from collections import Counter
from importlib import import_module
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
search = import_module("experiments.exp-232.build")
a, p = search.a, search.p


def screen(g, out, k):
    rng = random.Random(233 + k)
    allowed = a.CACHE | 2047
    early = [*p.signs, *range(47, 53)]
    stats = {n: Counter() for n in range(7)}
    for _, indices, parity in sorted(search.candidates(g, out), reverse=True):
        active = list(a.bits(parity))
        gates, values = search.base.change_basis(*a.reorder(g, out, indices), active)
        required = [p.substitute(v) for _, x, y, _ in gates[77:82] for v in (x, y)]
        items = [(j, p.substitute(x), p.substitute(y))
                 for j, (_, x, y, _) in enumerate(gates[82:], 82)]
        free, rest = a.batch(items, required, 0, 200)
        _, state = p.evaluate(gates, values, 82)
        for trial in range(350):
            n = trial % 7
            counts = stats[n]
            counts["trials"] += 1
            domain = a.CACHE ^ sum(1 << j for j in rng.sample(early, n))
            rng.shuffle(rest)
            first, left = a.batch(rest, required, 31 ^ (1 << active[0]), 45, allowed)
            last, mid = a.batch(left, required, 31, 45, domain)

            def fit(group, mask):
                return search.base.solve(required + [v for _, x, y in group for v in (x, y)], mask)

            transition = fit(mid, allowed)
            if transition is None:
                continue
            counts["solved"] += 1
            end = fit(last, domain)
            assert end is not None and not any(v & ~domain for v in end)
            def stalled(depth):
                counts[f"stall_{depth}"] += 1
            if search.prev.schedule(state, end, on_stall=stalled) is not None:
                counts["repaired"] += 1
                print(k, indices, parity, trial, flush=True)
    return stats


if __name__ == "__main__":
    results = {k: screen(*p.parse(rows), k) for k, rows in enumerate(p.m.load()) if k in (2, 4)}
    (HERE / "stats.json").write_text(json.dumps(results, indent=2) + "\n")
    print(results)
