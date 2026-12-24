---
id: exp-249
title: Isolate LP2 and J5 improvements with champion DQI
task: portfolio
status: ready_unsubmitted
result: Archive built and hash-checked, but Kaggle rejected submission creation with HTTP 400. The CLI upload completed, but Kaggle did not return a submission reference. The exact server-side cause is not exposed by the API.
date: 2026-12-24
---

This ablation keeps the official champion DQI `f49a1192` from exp-243 and swaps in the LP2 inverse `5eb49253` plus J5 chemistry `8d34195e` from exp-248. The archive SHA-256 is `8d2059c4fb52e6016c5b3ab5bc7e2643801f213e4e3a37641efa99d15c5e5427`.

All scored member hashes were checked. The archive was not assigned a Kaggle reference. `kaggle competitions submit` returned HTTP 400 at `CreateSubmission`. No official score is claimed.

