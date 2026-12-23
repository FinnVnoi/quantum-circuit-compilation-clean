---
id: exp-232
title: Relax final control constraints after their last use
task: dfthcsos
status: rejected
date: 2026-12-23
---

For loaders 2 and 4, a last-batch update must preserve the controls of its own and later products. Earlier products have already been used. Solve each column with that smaller set of constraints and try to measure all five encoded columns directly using exp-229.

| Loader | Seeded trials | Final systems solved | Phase schedules completed | Steps before stall |
|---|---:|---:|---:|---:|
| 2 | 960 | 115 | 0 | 9–10 |
| 4 | 2400 | 786 | 0 | 7–9 |

[Counts](stats.json) are trials, including possible repeats. A solved system only establishes the linear constraints. The reverse measurement planner stalled within 10 of 82 steps on every such trial. Of 901 stalls, 847 occurred at steps 8 or 9. Future searches should prioritize preserving the span of low-degree address terms for these early steps.

The compiler retained [exp-231](../exp-231/README.md) for all 15 loaders. All 16 chemistry member hashes matched. The alternate probes and symbolic checks therefore describe the retained circuits. No fresh official verifier run, packaging or Kaggle submission.

Restore exp-231 generated files and run the project Python with assertions enabled from the root using `python -B experiments/exp-232/build.py`. The screen uses 240 shuffles per eligible basis, seed 232 plus loader index and a coverage cutoff of 41.
