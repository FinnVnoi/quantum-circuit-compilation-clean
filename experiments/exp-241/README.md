---
id: exp-241
title: Import verified public V13 portfolio at leaderboard 33.94354
task: portfolio
status: imported_verified_partial
result: Exact public bundle. Inverse passed 256 inputs. DQI requires the official 102400-shot run.
date: 2026-12-24
---

Downloaded from `goodpjw2008/qcc-past-the-one-norm-kink-lb-33-9435` with Kaggle CLI. The notebook receipt reports public GM **33.94354586393499**.

Exact members and hashes are recorded in `receipt.json` and match the downloaded ZIP. The portfolio uses inverse `064a11bf` with official cost 58,597.4386, DQI `8cc4841a`, chemistry table `c51abff3`, and 15 chemistry loaders at 3,217 Toffoli per pass.

Local checks

- Inverse verifier passed `max_x=256`, one shot per x, 256-shot batch.
- DQI 1,024-shot probe was intentionally rejected by the verifier's statistical lower-bound gate. This is insufficient evidence of circuit failure.
- No full 200M inverse or 102,400-shot DQI rerun was needed because the notebook receipt supplies the official verifier results and exact hashes.

This is an imported public benchmark and was not submitted from this repository.
