"""Explore equivalent final encodings for cheaper phase repair."""
from importlib import import_module
from pathlib import Path
import sys
import random

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
prev = import_module("experiments.exp-229.build")
p, a = prev.p, prev.a
base = prev.base


def plan(g, out, k):
    if k not in (2, 4, 8):
        return prev.plan(g, out, k)
    rng = random.Random(231 + k)
    original = base.plan(g, out, k)
    _, groups, maps, _, extra, metadata = original
    gates, outputs = extra["parsed"]
    _, state = p.evaluate(gates, outputs, 82)
    required = [p.substitute(v) for _, x, y, _ in gates[77:82] for v in (x, y)]
    items = groups[2] + groups[3]
    best = prev.plan(g, out, k)
    for trial in range(2500):
        rng.shuffle(items)
        mid, last = a.batch(items, required, 31, 45, a.CACHE | 2047)
        end = base.solve(required + [v for _, x, y in last for v in (x, y)], a.CACHE)
        if end is None:
            continue
        for keep in (31,30,29,27,23,15):
            if 19 - keep.bit_count() >= best[0]:
                break
            terminal = [x if keep >> i & 1 else 0 for i,x in enumerate(end)]
            if prev.schedule(state, terminal) is None:
                continue
            transition = base.solve(required + [v for _,x,y in mid for v in (x,y)], a.CACHE | 2047)
            targets = maps[:2] + [transition, end, terminal]
            cost = sum(x != y for old,new in zip(targets, targets[1:]) for x,y in zip(old,new))
            best = (cost, groups[:2] + [mid,last,[]], targets, 47, {**extra,"cleanup":prev.cleanup},
                    {**metadata, "trial":trial, "keep":keep})
            if cost <= 14:
                return best
            break
    return best


if __name__ == "__main__":
    a.compiler.main(HERE, "exp-230", plan)
