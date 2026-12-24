# Kaggle submission endpoint diagnostics — 2026-12-25

- `exp-249` uploaded with message `x` and still returned HTTP 400 at `CreateSubmission`.
- Direct `KaggleApi.competition_submit(..., sandbox=True)` returned HTTP 403, as expected for a non-admin sandbox submission.
- Existing submission listing and leaderboard endpoints remain accessible.
- This separates archive validation from the failure. The server accepts the upload token but refuses creation of a normal submission.
- No additional candidate was submitted after this diagnostic.
