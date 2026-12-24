---
id: exp-240
title: Undo the full compressed encoding before q28 measurement
task: invsqrt
status: rejected
result: Full encoding undo preserved HMR count but failed to restore x.
date: 2026-12-23
---

Applying the reverse of all 13 encoding CX gates immediately before the original q28 HMR restored the scratch measurement count, but the reduced official verifier rejected the circuit because the x register was not restored. No submission was made.
