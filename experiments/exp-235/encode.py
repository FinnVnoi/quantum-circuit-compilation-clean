"""Find a flag encoding using exact truth tables on nine observed classes."""
import itertools
import json
from importlib import import_module
from pathlib import Path
import sys
import hashlib
import kickmix as km
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
screen = import_module("experiments.exp-235.screen")
FLAGS, scanner, xor = screen.FLAGS, screen.scanner, screen.xor

CODES = [126, 127, 125, 121, 113, 112, 96, 64, 0]


def classes(xs):
    masks = [xs < (1 << n) for n in (6, 8, 10, 14, 16, 18)]
    masks.insert(0, (xs >= 16) & (xs < 4096))
    return [int.from_bytes(np.packbits(v, bitorder="little"), "little") for v in masks]


def basis(columns):
    span = {0: []}
    for j, v in enumerate(columns):
        if v not in span:
            span.update({x ^ v: terms+[j] for x, terms in span.items()})
    return span


def find(required=()):
    flags = [sum(((x >> i) & 1) << j for j, x in enumerate(CODES)) for i in range(7)]
    # Systematic encodings retain four pivot wires and add dropped bits by CX.
    best = None
    for kept in itertools.combinations(range(7), 4):
        dropped = sorted(set(range(7))-set(kept))
        for masks in itertools.product(range(8), repeat=4):
            cost = sum(m.bit_count() for m in masks)
            if best and cost >= best[0]:
                continue
            rows = [(1 << i) ^ xor([1 << j for j in dropped], m)
                    for i, m in zip(kept, masks)]
            if not all(v in basis(rows) for v in required):
                continue
            values = [flags[i] ^ xor([flags[j] for j in dropped], m)
                      for i, m in zip(kept, masks)]
            pairs = list(itertools.combinations_with_replacement(range(4), 2))
            span = basis([values[i] & values[j] for i, j in pairs])
            if all(flags[j] in span for j in dropped):
                best = cost, dict(kept=[FLAGS[i] for i in kept], dropped=[FLAGS[j] for j in dropped],
                                  masks=masks, repairs=[[pairs[t] for t in span[flags[j]]] for j in dropped])
    return best


if __name__ == "__main__":
    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == json.loads((HERE.parent / "exp-231/inverse.json").read_text())["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    failed = {int(i) for i, rec in json.loads((HERE/"results.json").read_text()).items()
              if not rec["repairable"]}
    assert failed == {a ^ b for a, b in itertools.combinations(CODES, 2)}
    for start in range(1, 3133453, 65536):
        xs = np.arange(start, min(start+65536, 3133453), dtype=np.uint64)
        expected = classes(xs)
        observed = []
        def check(line, op, args, q, ones):
            if line == 31009:
                observed.append([q[i] for i in FLAGS])
        for mode in ("0", "1", "random"):
            observed.clear()
            scanner.scan(rows, mode, xs, inspect=check)
            assert observed == [expected]
    gates = screen.controls(rows)
    required = []
    for line, mask in reversed(gates):
        if mask in basis(required):
            continue
        if len(required) == 4:
            break
        required.append(mask)
    cost, result = find(required)
    result["after"] = line
    result["controls"] = {m: basis([(1 << FLAGS.index(w)) ^ xor(
        [1 << FLAGS.index(j) for j in result["dropped"]], t)
        for w, t in zip(result["kept"], result["masks"])])[m]
        for i, m in gates if i > line}
    print(cost, result)
    (HERE/"encoding.json").write_text(json.dumps(result, indent=2)+"\n")
