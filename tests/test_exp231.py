"""Regression checks for the expanded final-batch search."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "experiments"


def read(exp, name):
    return json.loads((ROOT / f"exp-{exp}" / name).read_text(encoding="utf-8-sig"))


class TestExpandedSearch(unittest.TestCase):
    def test_selected_plans(self):
        selected = {p["loader"]: p for p in read(231, "plans.json") if p["promoted"]}
        self.assertEqual(set(selected), {4, 8})
        before = read(230, "checks.json")
        after = read(231, "checks.json")
        proofs = read(231, "proofs.json")
        self.assertEqual(len(after), 15)
        for k, (old, new, proof) in enumerate(zip(before, after, proofs, strict=True)):
            self.assertEqual((old["loader"], new["loader"], proof["loader"]), (k, k, k))
            self.assertEqual(old["ccx"] - new["ccx"], {4: 2, 8: 1}.get(k, 0))
            self.assertEqual((proof["addresses"], proof["symbolic_word_bits"]), (1219, 35))
            self.assertEqual(new["disagreements"], 0)
            if k in selected:
                self.assertEqual(selected[k]["estimate"], new["ccx"])
                self.assertLess(selected[k]["trial"], 2500)
        self.assertEqual(sum(row["ccx"] for row in after), 3410)

    def test_pinned_members(self):
        old, new = [read(i, "package.json")["members"] for i in (230, 231)]
        self.assertEqual(len(new), 18)
        self.assertEqual(old.keys(), new.keys())
        self.assertEqual({k for k in new if old[k]["expected_sha256"] != new[k]["expected_sha256"]},
                         {"dfthcsos/angle_k_4.kmb", "dfthcsos/angle_k_8.kmb"})
        report = read(231, "verifier.log")
        self.assertEqual((report["status"], report["verified_shots"]), ("PASS", 78016))
        self.assertEqual(report["resources"]["angles_toffoli_per_pass"], 3410)
        result = read(231, "results.json")
        self.assertEqual(result["hashes"]["invsqrt"], read(231, "inverse.json")["sha256"])
        self.assertEqual(result["hashes"]["dfthcsos"], report["submission_sha256"])
        self.assertGreater(result["projected_gm"], read(230, "results.json")["projected_gm"])
