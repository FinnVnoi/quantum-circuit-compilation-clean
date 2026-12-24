---
id: exp-236
title: Assemble compressed inverse cleanup with renamed measurement guards
task: invsqrt
status: rejected
result: x restored, but verifier found a 0.5-turn phase error at x=2.
date: 2026-12-23
---

Exp-235's three-wire compression was spliced into the inverse cleanup and its temporary measurement bits were renamed to the original guard names. The circuit parsed and restored the input register, but the official inverse verifier rejected it with a half-turn phase error at x=2. This shows that local fragment equivalence is insufficient when measurement outcomes are consumed by later conditional phase corrections.

No submission was made. Keep exp-230/exp-231 as the verified inverse. The generated candidate is retained only as a debugging artifact.
