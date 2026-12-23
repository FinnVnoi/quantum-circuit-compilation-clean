"""Exact Boolean guard propagation with one formal variable per HMR."""
from collections import defaultdict

ONE = frozenset([0])


def product(a, b):
    result = set()
    for x in a:
        for y in b:
            result.symmetric_difference_update([x | y])
    return frozenset(result)


def dead_gates(rows):
    stack = [ONE]
    bits = defaultdict(frozenset)
    dead = {}
    for line, row in enumerate(rows, 1):
        op, *args = row.split()
        guard = stack[-1]
        if "if" in args:
            guard = product(guard, bits[args[-1]])
        if op == "PUSH_CONDITION":
            stack.append(guard)
        elif op == "POP_CONDITION":
            stack.pop()
        elif op == "BIT_INVERT":
            bits[args[0]] ^= guard
        elif op == "HMR":
            name = args[1]
            outcome = frozenset([1 << line])
            bits[name] ^= product(guard, bits[name] ^ outcome)
        elif op.startswith("BIT_"):
            raise ValueError(row)
        elif not guard and op in ("CCX", "CCZ", "CSWAP"):
            dead[line] = row
    assert stack == [ONE]
    return dead


if __name__ == "__main__":
    import json
    from screen import HERE, km, hashlib

    path = HERE.parent / "exp-230/out/invsqrt.kmb"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == json.loads(
        (HERE / "results.json").read_text())["sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    dead = dead_gates(rows)
    print(dead)
    (HERE / "dead.json").write_text(json.dumps(dead, indent=2)+"\n")
