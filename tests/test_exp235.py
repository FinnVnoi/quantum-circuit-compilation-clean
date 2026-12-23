"""Check the fragment on every class, measurement branch and data basis vector."""
from importlib import import_module
import json
import unittest

enc = import_module("experiments.exp-235.encode")


def simulate(rows, q, outcomes):
    phase = 0
    bit = 0
    for line in rows:
        op, *args = line.split()
        if "if" in args:
            if not bit:
                continue
            args = args[:-2]
        a = [int(t[1:]) for t in args]
        if op == "HMR":
            bit, outcomes = outcomes & 1, outcomes >> 1
            phase ^= q[a[0]] * bit
            q[a[0]] = 0
        elif op in ("Z", "CZ"):
            phase ^= q[a[0]] & q[a[-1]]
        elif op == "CX":
            q[a[1]] ^= q[a[0]]
        elif op == "CCX":
            q[a[2]] ^= q[a[0]] & q[a[1]]
        elif op == "CSWAP":
            _, i, j = a
            flip = (q[i] ^ q[j]) & q[a[0]]
            q[i] ^= flip
            q[j] ^= flip
        else:
            raise ValueError(line)
    return q, phase


class CompressionTests(unittest.TestCase):
    def test_fragment(self):
        spec = json.loads((enc.HERE / "encoding.json").read_text())
        rows = (enc.HERE / "fragment.txt").read_text().splitlines()
        reference = (enc.HERE / "reference.txt").read_text().splitlines()
        self.assertEqual(sum(r.startswith("HMR") for r in rows), 3)
        for code in enc.CODES:
            for high in (0, 1):
                q = [0] * 36
                for i, w in enumerate(enc.FLAGS):
                    q[w] = (code >> i) & 1
                q[24] = high
                q[33] = sum(q[w] for w in (23, 24, 25, 26, 28, 30)) % 2
                # Pack independent data basis vectors. Controls broadcast to all lanes.
                ones = (1 << 23) - 1
                q = [v * ones for v in q]
                for i, w in enumerate([*range(22), 32]):
                    q[w] = 1 << i
                expected, _ = simulate(reference, q.copy(), 0)
                for w, mask in zip(spec["kept"], spec["masks"]):
                    expected[w] ^= enc.xor([q[j] for j in spec["dropped"]], mask)
                for w in spec["dropped"]:
                    expected[w] = 0
                for branch in range(8):
                    self.assertEqual(simulate(rows, q.copy(), branch), (expected, 0))
