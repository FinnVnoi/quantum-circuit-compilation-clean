"""Measure one parity while preserving every remaining nonlinear control."""
from importlib import import_module
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
import kickmix as km

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
scanner = import_module("experiments.exp-189.scan")
FLAGS = [30, 29, 25, 28, 26, 22, 23]


def controls(rows):
    mask = 0
    result = []
    for line, row in enumerate(rows, 1):
        if not 31002 <= line <= 31143:
            continue
        op, *args = row.split()
        if op == "CX" and args[1] == "q33":
            bit = int(args[0][1:])
            assert bit in FLAGS + [24]
            if bit in FLAGS:
                mask ^= 1 << FLAGS.index(bit)
        elif op in ("CCX", "CSWAP"):
            assert args[0] == "q33"
            result.append((line, mask))
        else:
            assert op == "CX" and "q33" not in args
    assert not mask and len(result) == 28
    return result


def xor(values, mask):
    value = 0
    for j, v in enumerate(values):
        if mask >> j & 1:
            value ^= v
    return value


def insert(basis, v):
    while v:
        k = v.bit_length()
        if k not in basis:
            basis[k] = v
            return True
        v ^= basis[k]
    return False


def recover(states, flags, delta):
    # Retain the hyperplane orthogonal to delta, dropping the pivot flag.
    p = (delta & -delta).bit_length()-1
    target = flags[p]
    kept = [v ^ (target if delta >> j & 1 else 0)
            for j, v in enumerate(flags) if j != p]
    basis = {}
    seen = set()
    for data in states:
        wires = kept + list(data)
        for j, v in enumerate(wires):
            if not v or v in seen:
                continue
            for w in wires:
                insert(basis, v & w)
            seen.add(v)
        while target and target.bit_length() in basis:
            target ^= basis[target.bit_length()]
        if not target:
            return True
    return False


def screen(rows, xs):
    gates = controls(rows)
    snapshots = {}

    def observe(line, op, args, q, ones):
        if 31002 <= line <= 31284:
            snapshots[line] = tuple(q) + (ones,)

    scanner.scan(rows, "1", xs, inspect=observe)
    first = snapshots[gates[0][0]]
    flags = [first[i] for i in FLAGS]
    states = []
    for line, m in gates:
        q = snapshots[line]
        assert [q[i] for i in FLAGS] == flags
        assert q[33] ^ xor(flags, m) in (0, q[24])
        states.append((*q[:22], q[24], q[32], q[36]))
    # First cleanup CCX follows only affine data operations and flag erasures.
    end = snapshots[31284]
    states.append((*end[:22], end[24], end[36]))
    result = {}
    for delta in range(1, 128):
        start = max([0] + [i+1 for i, (_, m) in enumerate(gates)
                           if (m & delta).bit_count() % 2])
        result[delta] = dict(remaining=len(gates)-start,
                             repairable=recover(states[start:], flags, delta))
    return result


if __name__ == "__main__":
    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == json.loads((HERE.parent / "exp-231/inverse.json").read_text())["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    xs = np.concatenate([np.arange(1, 65537, dtype=np.uint64),
                         np.random.default_rng(235).integers(65537, 3133453, 65536, dtype=np.uint64)])
    results = screen(rows, xs)
    print([i for i, rec in results.items() if rec["repairable"]])
    (HERE / "results.json").write_text(json.dumps(results, indent=2)+"\n")
