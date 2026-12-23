---
id: exp-233
title: Reserve early products before packing the middle batch
task: dfthcsos
status: rejected
result: 152 linear solutions across 4900 trials. All stalled at step 8 or 9.
date: 2026-12-23
---

For each basis from [exp-232](../exp-232/README.md), pack the first batch as before. Reserve a random subset of the five sign wires and six earliest product wires. Pack the final batch using the remaining cache and fit the middle batch with address borrowing. Require all five product updates to preserve all controls. The packing order and control constraints both changed, so the success rates cannot isolate the effect of either change.

| Reserved wires | Loader 2 solved / 200 | Loader 4 solved / 500 |
|---:|---:|---:|
| 0 | 4 | 96 |
| 1 | 0 | 39 |
| 2 | 0 | 10 |
| 3 | 0 | 2 |
| 4 | 0 | 1 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |

[All 152 solutions](stats.json) stalled after eight or nine reverse measurement steps. Retain [exp-231](../exp-231/README.md). No new circuit or submission. A future search could constrain the recoverable span of products directly.

Run `.venv/Scripts/python.exe -B experiments/exp-233/build.py` from the root with the exp-232 inputs. Seeds are 233 plus loader index. Each basis gets 350 trials.
