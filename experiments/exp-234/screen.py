"""Screen cubic signs against quadratic phases at multiple circuit locations."""
import hashlib
import json
import sys
from importlib import import_module
from itertools import combinations_with_replacement
from pathlib import Path

import kickmix as km
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
scanner = import_module("experiments.exp-189.scan")
PAIRS = list(combinations_with_replacement(range(37), 2))


def residuals(states, target):
    basis = {}
    for state in states:
        for a, b in PAIRS:
            v = state[a] & state[b]
            while v:
                k = v.bit_length()
                if k not in basis:
                    basis[k] = v
                    break
                v ^= basis[k]
        while target and target.bit_length() in basis:
            target ^= basis[target.bit_length()]
        yield bool(target)


def trace(rows, mode, xs):
    events = {}

    def gate(line, op, indices, q, ones):
        events[line] = (*q, ones)

    def phase(line, indices, q, ones):
        events[line] = (*q, ones)

    scanner.scan(rows, mode, xs, inspect=gate, inspect_phase=phase)
    return events


def screen(rows, modes, xs):
    sites = [i for i, row in enumerate(rows, 1) if row.startswith("CCZ ")]
    records = {}
    for line in sites:
        nearby = [i for i, row in enumerate(rows, 1)
                  if row.startswith(("CCX ", "CSWAP ")) and abs(i-line) <= 200]
        pivots = [line] + sorted(nearby, key=lambda i: abs(i-line))[:8]
        records[line] = dict(pivots=pivots, rejected={}, traces=0)
    for mode in modes:
        events = trace(rows, mode, np.arange(1, 65537, dtype=np.uint64) if mode == "1" else xs)
        for line, rec in records.items():
            if line not in events or len(rec["rejected"]) == len(rec["pivots"]):
                continue
            rec["traces"] += 1
            a, b, c = [int(t[1:]) for t in rows[line-1].split()[1:4]]
            state = events[line]
            target = state[a] & state[b] & state[c]
            # Missing conditional sites contribute no phase on this trace.
            states = (events.get(i, (0,)*37) for i in rec["pivots"])
            for j, failed in enumerate(residuals(states, target)):
                if failed:
                    rec["rejected"].setdefault(j, mode)
        if all(len(r["rejected"]) == len(r["pivots"]) for r in records.values()):
            break
    return records


if __name__ == "__main__":
    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == json.loads((HERE.parent / "exp-231/inverse.json").read_text())["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    xs = np.concatenate([scanner.inputs(), np.random.default_rng(234).integers(
        1, 3133453, 12288, dtype=np.uint64)])
    records = screen(rows, ["0", "1", "random", *range(234, 330)], xs)
    print([(k, len(v["rejected"]), len(v["pivots"]), v["traces"]) for k,v in records.items()])
    (HERE / "results.json").write_text(json.dumps(dict(sha256=digest, random_trace_draws=len(xs), ones_trace_draws=65536, sites=records), indent=2)+"\n")
