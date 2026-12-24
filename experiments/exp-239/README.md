---
id: exp-239
title: Restore encoded flag targets before each original HMR
task: invsqrt
status: rejected
result: q30 remained dirty after target-wise CX restoration.
date: 2026-12-23
---

Target-wise restoration before the original HMR sequence did not undo the q30 state change introduced by the compressed encoding. The reduced verifier rejected the circuit because q30 was dirty. No submission was made.
