import unittest
from importlib import import_module

screen = import_module("experiments.exp-234.screen")


class PhaseSpanTests(unittest.TestCase):
    def test_product_becomes_available(self):
        # Truth tables for all eight inputs of a three-bit register.
        a, b, c = 0xaa, 0xcc, 0xf0
        start = (a, b, c) + (0,) * 33 + (255,)
        later = (a & b, c) + (0,) * 34 + (255,)
        target = a & b & c
        self.assertEqual(list(screen.residuals([start, (0,)*37, later], target)),
                         [True, True, False])

    def test_combination_requires_both_locations(self):
        first = (0xaa,) + (0,) * 35 + (255,)
        second = (0xcc,) + (0,) * 35 + (255,)
        self.assertEqual(list(screen.residuals([first, second], 0x66)), [True, False])
        self.assertEqual(list(screen.residuals([first, second], 0x88)), [True, True])

    def test_constant_and_pair(self):
        state = (0xaa, 0xcc) + (0,) * 34 + (255,)
        self.assertEqual(list(screen.residuals([state], 0x77)), [False])


class GuardTests(unittest.TestCase):
    def test_conditional_overwrite_and_inversion(self):
        guards = import_module("experiments.exp-234.guards")
        rows = ["HMR q1 b0", "PUSH_CONDITION if b0", "BIT_INVERT b1 if b0",
                "HMR q2 b1 if b0", "CCX q0 q1 q2 if b1", "POP_CONDITION",
                "BIT_INVERT b0", "PUSH_CONDITION if b0", "CCZ q0 q1 q2 if b1",
                "POP_CONDITION"]
        self.assertEqual(guards.dead_gates(rows), {9: rows[8]})

    def test_pinned_screen(self):
        import json
        sites = json.loads((screen.HERE / "results.json").read_text())["sites"]
        dead = json.loads((screen.HERE / "dead.json").read_text())
        self.assertEqual(len(sites), 16)
        self.assertEqual({i for i in sites if i in dead}, {"20510"})
        self.assertEqual(sum("2" in rec["rejected"] for rec in sites.values()), 15)
        self.assertEqual(sum("8" in rec["rejected"] for rec in sites.values()), 3)
        causal = json.loads((screen.HERE / "causal.json").read_text())
        self.assertEqual(set(causal), set(sites) - set(dead))
        for rec in causal.values():
            self.assertTrue(rec["rejected"])
            self.assertGreater(min(rec["checkpoints"]), rec["last_write"])
