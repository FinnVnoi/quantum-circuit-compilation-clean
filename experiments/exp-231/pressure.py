"""Measure affine pressure on the pinned inverse before attempting Q35."""
import hashlib
import json
from importlib import import_module
from pathlib import Path
import sys

import kickmix as km

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
scanner = import_module("experiments.exp-189.scan")


if __name__ == "__main__":
    parent = HERE.parent / "exp-230"
    receipt = json.loads((parent / "upstream_inverse.json").read_text())
    path = parent / "out/invsqrt.kmb"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == receipt["circuit_sha256"]
    rows = str(km.Circuit.from_file(path, format="kmb")).splitlines()
    samples = scanner.inputs()
    result = dict(sha256=digest, samples=len(samples), branches={},
                  extra_toffoli_budget=receipt["toffoli_equivalent"] / 35)
    for mode in ("0", "1", "random"):
        record = scanner.scan(rows, mode, samples)
        intervals = record.pop("intervals")
        record["interval_digest"] = hashlib.sha256(json.dumps(intervals).encode()).hexdigest()
        result["branches"][mode] = record
    (HERE / "inverse.json").write_text(json.dumps(result, indent=2) + "\n")
