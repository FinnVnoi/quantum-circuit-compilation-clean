---
id: exp-237
title: Preserve the original HMR sequence while inserting flag encoding
task: invsqrt
status: rejected
result: Original HMR count restored, but q30 remained dirty after direct encoding insertion.
date: 2026-12-23
---

This control test inserted the reversible 13-CX encoding from exp-235 immediately before the original q28 measurement and retained the complete original cleanup. It preserved all 1,292 original HMR operations, but the official inverse verifier rejected the circuit because scratch q30 was not restored.

The result rules out direct insertion without an inverse encoding or a branch-aware rewrite. No submission was made. Keep exp-230/exp-231 as the verified inverse.
