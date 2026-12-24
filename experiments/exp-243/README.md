---
id: exp-243
title: Reproduce exp331 portfolio artifact scored 33.94667
task: portfolio
status: imported_verified_partial
result: Exact exp331 artifact downloaded from Gatewood notebook. Inverse spot PASS and chemistry PASS.
date: 2026-12-24
---

Source notebook

`gatewood/how-to-hit-33-94667-quantum-exact-lab`.

The downloaded `submission.zip` contains the inverse from exp-241, a new DQI, and a new chemistry table. The Kaggle submission receipt is `60396723` with public score **33.94667**.

Hashes

- `invsqrt.kmb` `064a11bfb481ac0cfb3edc58b718b83d3b5194c1b5b1aaff5d2207570f2d6beb`
- `dqi.kmb` `f49a11922191ac96babec2aff5e42f61efa242c877b688cd8ce1cdfeb6e23170`
- `dfthcsos/submission.npz` `0fd9ad9c1d4ad2d4a29a2347d23c9231e0cbb806f90de6d29512e3166f3d3881`

Local evidence

- Inverse official verifier passed `max_x=256`, one shot per x.
- Chemistry official verifier passed all 1,219 addresses with one shot per address. Cost was `243995920.2960325`, 3,217 Toffoli per pass, 405 qubits.
- The source notebook reports inverse cost `58597.438634510036`, DQI cost `304591841522.0662`, and chemistry cost `243995920.0541506` at the full official settings. Its full verifier receipt reports 200,540,928 inverse shots and 102,400 DQI shots.

The full 1 GB DQI verifier was not rerun locally. The public receipt and exact artifact hashes are retained as the evidence for that component. This artifact was already submitted as `60396723`, so no duplicate submission was made.
