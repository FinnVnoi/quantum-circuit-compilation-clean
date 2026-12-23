"""Check that only the two selected chemistry loaders changed."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1] / "experiments"


def read(exp, name):
    return json.loads((ROOT / f"exp-{exp}" / name).read_text(encoding="utf-8-sig"))


class TestReorderedProducts(unittest.TestCase):
    def test_plans_and_proofs(self):
        plans = read(230, "plans.json")
        promoted = {row["loader"]: row for row in plans if row["promoted"]}
        self.assertEqual(set(promoted), {12, 14})
        before = read(229, "checks.json")
        after = read(230, "checks.json")
        proofs = read(230, "proofs.json")
        self.assertEqual(len(after), 15)
        for k, (old, new, proof) in enumerate(zip(before, after, proofs, strict=True)):
            self.assertEqual((old["loader"], new["loader"], proof["loader"]), (k, k, k))
            self.assertEqual((proof["addresses"], proof["symbolic_word_bits"]), (1219, 35))
            self.assertEqual(new["disagreements"], 0)
            self.assertLessEqual(new["width"], 128)
            self.assertEqual(old["ccx"] - new["ccx"], int(k in promoted))
            if k in promoted:
                plan = promoted[k]
                self.assertEqual(plan["estimate"], new["ccx"])
                self.assertEqual(plan["keep"], 31)
                self.assertEqual(len(set(plan["omitted"])), 5)
                self.assertTrue(set(plan["omitted"]) <= set(range(74, 82)))
        self.assertEqual(sum(row["ccx"] for row in after), 3413)

    def test_archive_and_cost(self):
        old, new = [read(i, "package.json")["members"] for i in (229, 230)]
        self.assertEqual(old.keys(), new.keys())
        self.assertEqual(len(new), 18)
        changed = {k for k in new if old[k]["expected_sha256"] != new[k]["expected_sha256"]}
        self.assertEqual(changed, {f"dfthcsos/angle_k_{k}.kmb" for k in (12, 14)})
        report = read(230, "verifier.log")
        self.assertEqual((report["status"], report["verified_shots"]), ("PASS", 78016))
        self.assertEqual(report["resources"]["angles_toffoli_per_pass"], 3413)
        result = read(230, "results.json")
        self.assertEqual(report["submission_sha256"], result["hashes"]["dfthcsos"])
        self.assertGreater(result["projected_gm"], read(229, "results.json")["projected_gm"])
