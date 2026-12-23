---
id: exp-235
title: Compress the inverse flags before the final controlled swaps
task: invsqrt
status: fragment_verified
result: Seven flags compressed to four before 14 nonlinear gates. Final cleanup unresolved.
date: 2026-12-23
---

The [exp-230 inverse](../exp-230/upstream_inverse.json) uses seven flags at q30, q29, q25, q28, q26, q22 and q23. At line 31009 they encode membership in [16,4096) and the six upper bounds 64, 256, 1024, 16384, 65536 and 262144 (exclusive). We checked all 3133452 valid integers on three fixed measurement traces (zero, one and exp-189 random). This covers nine flag patterns. Four binary wires are necessary to distinguish them using the flags alone.

## Search

[Screen](screen.py) considers all 127 nonzero directions along which to merge pairs of flag words. Retain six independent parities orthogonal to the direction. Start after the last control outside that span and test whether the lost bit is quadratic on the retained bits and data at available checkpoints. On 131072 draws, 94 pass this necessary test. The 33 failures are exactly the distinct pairwise XORs of the nine patterns.

[Encoding](encode.py) searches four retained wires with additions from the three erased wires. Without downstream constraints three CX suffice. To retain the longest suffix of control parities of rank four, the [chosen encoding](encoding.json) uses seven CX. A fifth independent control occurs at line 31091. Eleven Z or CZ terms repair the three measurements. The [fragment](fragment.txt) replaces [lines 31092 through 31143](reference.txt) of the pinned Kaliden inverse from [exp-225](../exp-225/README.md).

## Scope

Kickmix parses the fragment and counts 14 Toffoli-like gates, unchanged. The [test](../../tests/test_exp235.py) compares the transformed outputs and zero residual sign on all nine patterns, both q24 values and all eight fresh measurement branches. Each fixed control setting acts linearly on the data, so the packed basis covers every data word. The test assumes q33 holds the incoming control parity.

The remaining four flags require a new cleanup after line 31253. The original cleanup reads erased wires. Do not splice this fragment into a submission on its own. No full verifier run or score change. Next search for a low-cost measurement order on the four encoded flags using the restored input bits.

Run screen.py, encode.py and fragment.py in order with the project interpreter and assertions enabled. Run the unittest from the root with python -B -m unittest tests.test_exp235.
