"""Retest each live site after excluding checkpoints before its guard writes."""
import json
import numpy as np
from screen import HERE, km, scanner, trace, residuals, hashlib


def guards(rows):
    writes = {}
    stack = []
    for i, row in enumerate(rows, 1):
        op, *args = row.split()
        dep = writes.get(args[-1], 0) if "if" in args else 0
        if op == "PUSH_CONDITION":
            stack.append(dep)
        elif op == "POP_CONDITION":
            stack.pop()
        elif op == "HMR":
            writes[args[1]] = i
        elif op == "BIT_INVERT":
            writes[args[0]] = i
        elif op == "CCZ":
            yield i, max([dep, *stack])


if __name__ == "__main__":
    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    report = json.loads((HERE / "results.json").read_text())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == report["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    dead = json.loads((HERE / "dead.json").read_text())
    result = {}
    for i, start in guards(rows):
        if str(i) in dead:
            continue
        rec = report["sites"][str(i)]
        pivots = [j for j in rec["pivots"] if j > start]
        mode = rec["rejected"][str(len(rec["rejected"])-1)]
        xs = np.arange(1, 65537, dtype=np.uint64) if mode == "1" else np.concatenate(
            [scanner.inputs(), np.random.default_rng(234).integers(1, 3133453, 12288, dtype=np.uint64)])
        events = trace(rows, mode, xs)
        a, b, c = [int(t[1:]) for t in rows[i-1].split()[1:4]]
        q = events[i]
        failed = list(residuals([events[j] for j in pivots if j in events], q[a]&q[b]&q[c]))[-1]
        result[i] = dict(last_write=start, checkpoints=pivots, mode=mode, rejected=failed)
    print([i for i, rec in result.items() if not rec["rejected"]])
    (HERE / "causal.json").write_text(json.dumps(result, indent=2)+"\n")
