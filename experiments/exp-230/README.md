---
id: exp-230
title: Select omitted products for measurement cleanup
task: dfthcsos
status: verified_local
date: 2026-12-23
---

The default local verifier passed 78016 shots. The portfolio projection rose from 33.54924903 to 33.55262523. Only loaders 12 and 14 changed. No submission was made.

| Metric | exp-229 | exp-230 |
|---|---:|---:|
| CCX per pass | 3415 | 3413 |
| Chemistry cost | 251511662.47 | 251435745.88 |
| Qubits | 405 | 405 |
| Reaction depth | 1310 | 1311 |
| Operations | 716165 | 712924 |

## Selection

Removing the final ten clean-wire constraints in exp-227 left all four large schedules at four blocks. The experiment instead targets the five masked loaders above 14 transitions in exp-229. Search five-product subsets of gates 74 through 81, rank shared-control parities by coverage and try 36 seeded orders. Borrow address wires only for intermediate groups. Accept a final encoding only if exp-229 can recover every phase. Stop at 14 transitions per loader. The coverage filter and early stopping make this a heuristic.

Loader 12 retains products 74, 77, 79, 80 and 81 in encoded form at measurement. Loader 14 uses 74 through 78 with parity mask 3. Each saves one CCX. The [plans](plans.json) record zero-based indices. The [proofs](proofs.json) cover arbitrary 35-bit targets, measurement signs and 1219 addresses. Alternate probes also passed.

## Replay

Restore the [exp-229 inputs](../exp-229/README.md) and generated loaders. Run from the repository root with assertions enabled. The inverse and DQI reports are reused by hash from the Kaliden kernel and exp-182 respectively.

```powershell
python -B experiments/exp-230/build.py
python -B data/verifiers/dfthcsos/verify.py experiments/exp-230/out/dfthcsos > experiments/exp-230/verifier.log
python -B experiments/exp-230/assemble.py
python -B src/tools/portfolio_receipt.py experiments/exp-230/receipt.json
```
