---
id: exp-231
title: Extend the final batch search for chemistry loaders
task: dfthcsos
status: verified_local
date: 2026-12-23
---

The three masked loaders above 14 transitions in exp-230 were 2, 4 and 8. Starting from the exp-228 first batch, shuffle the remaining outputs up to 2500 times with seed 231 plus the loader index. Require a final batch without address-wire borrowing and a valid exp-229 measurement schedule. The search prunes by estimated transition count and stops early at 14. It is heuristic.

| Loader | Previous CCX | New CCX | Zero-based trial | Retained mask |
|---|---:|---:|---:|---:|
| 4 | 222 | 220 | 257 | 23 |
| 8 | 220 | 219 | 587 | 31 |

Loader 2 tied. The other 16 archive members match exp-230. All 15 loaders passed the symbolic arbitrary-word and phase checks across 1219 addresses and alternate probes. Default chemistry verification passed 78016 shots at Q405. CCX per pass fell from 3413 to 3410, reaction depth from 1311 to 1310 and cost from 251435745.88 to 251321870.99. Operation count rose from 712924 to 716828.

Local GM rose from 33.55262523 to 33.55769207. The archive reuses the Kaliden upstream inverse and exp-182 M15 DQI reports by hash. No submission.

## Inverse screen

[Fixed branch scans](inverse.json) on 4096 inputs found 293, 308 and 306 intervals of full affine rank. A 35-qubit circuit at unchanged synthesis cost can spend 46.72 more mean Toffolis before losing the saving. Paying one per interval would exceed that budget on each trace. The samples neither establish the expected number of intervals nor exclude a different carry schedule.

## Replay

Restore [exp-230](../exp-230/README.md) inputs and generated outputs. Run from the repository root with assertions enabled.

```powershell
python -B experiments/exp-231/pressure.py
python -B experiments/exp-231/build.py
python -B data/verifiers/dfthcsos/verify.py experiments/exp-231/out/dfthcsos > experiments/exp-231/verifier.log
python -B experiments/exp-231/assemble.py
python -B src/tools/portfolio_receipt.py experiments/exp-231/receipt.json
```
