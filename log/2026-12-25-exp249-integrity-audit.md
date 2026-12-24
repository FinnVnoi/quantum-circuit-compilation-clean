# exp249 archive integrity audit — 2026-12-25

- ZIP opens cleanly with `ZipFile.testzip() == None`.
- All three candidate archives contain the same 18 required members.
- No duplicate ZIP member names were found.
- `exp-249` differs from scored `exp-248` only in `dqi.kmb`, `invsqrt.kmb`, and `dfthcsos/submission.npz`, as intended.
- The local archive is structurally valid. Kaggle's HTTP 400 is therefore occurring after upload during submission creation.
