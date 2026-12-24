---
id: exp-238
title: Restore q30 before original flag cleanup
task: invsqrt
status: rejected
result: Reduced verifier passed 256 shots, full verifier found dirty q29.
date: 2026-12-23
---

This control test inserted exp-235's reversible encoding and immediately restored q30 before the original HMR sequence. The reduced verifier passed 16 inputs with 16 shots each and the Toffoli cost remained 1559. The full 64-shot verifier rejected the circuit because scratch q29 did not return to zero.

No submission was made. The verified exp-230/exp-231 inverse remains the baseline.
