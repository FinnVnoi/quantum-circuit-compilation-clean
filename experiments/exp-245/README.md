---
id: exp-245
title: Import 33.95 private-salt chemistry variant
task: dfthcsos
status: imported_verified_partial
result: Same inverse and DQI as exp331, new chemistry table passes one-shot verification.
date: 2026-12-24
---

Source notebook `alexchilton/33-95-lb-which-circuits-survive-private-salt`.

Hashes

- inverse `064a11bfb481ac0cfb3edc58b718b83d3b5194c1b5b1aaff5d2207570f2d6beb`
- DQI `f49a11922191ac96babec2aff5e42f61efa242c877b688cd8ce1cdfeb6e23170`
- chemistry table `87e0795bfbfb6a4dd99947a3ecfb064c380da100f69af1dae5e4c7464fc36b54`

The chemistry verifier passed all 1,219 addresses with one shot per address. Local cost was `243995920.05102694`, essentially equal to exp331's `243995920.0541506`. The table has a different submission SHA and reaction depth, but no meaningful measured cost improvement. No submission was made.
