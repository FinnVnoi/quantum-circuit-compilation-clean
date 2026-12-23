---
id: exp-234
title: Move cubic inverse signs across nearby nonlinear gates
task: invsqrt
status: rejected
result: All 15 reachable CCZ sites fail with the nearest two checkpoints.
date: 2026-12-23
---

The [pinned inverse](../exp-231/inverse.json) has 16 CCZ instructions. [Boolean propagation](guards.py) represents each measurement by a fresh variable, tracks conditional overwrites and nested guards as multilinear polynomials over GF(2), and finds [13 unreachable CCX and one unreachable CCZ](dead.json). Line 20510 requires both b347 and the inverted b353. Here b353 before inversion equals b347 because b109 and b117 are zero at the relevant reads and both b347 and b538 equal b400. Removing unreachable gates saves no mean Toffolis.

[Screen](screen.py) uses the original site plus up to eight nearest CCX or CSWAP locations within 200 lines. For each executed CCZ it reduces the sign against all single and pair signs before each executed checkpoint, accumulating the span in distance order. A nonzero residual on any trace rules out that prefix even with independent coefficients per trace.

[Results](results.json) use one-based circuit lines. Each rejected key is a zero-based prefix endpoint and its value identifies the first witness. All 15 reachable sites fail through endpoint 2. Three fail even through endpoint 8. The [second screen](causal.json) retains only checkpoints after the last syntactic write to each direct guard bit before its use. All 15 reachable sites fail on the recorded witnesses, including the other 12. This restriction models reusing the same guards. It does not exclude alternative controls, joint sign rewrites or rescheduled measurements.

Trace 1 uses inputs 1 through 65536. The other 98 traces use the exp-189 sample plus 12288 seeded draws. The denser low-input run rejected line 31274, which survived the smaller sample. Stop checking a site after the largest prefix fails.

Restore exp-230/out/invsqrt.kmb. Run screen.py then guards.py and causal.py with the project interpreter and assertions enabled. No circuit modification, verifier run or submission.
