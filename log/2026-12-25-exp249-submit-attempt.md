# exp249 submission attempt

- UTC date: 2026-12-25
- Candidate: `experiments/exp-249/submission.zip`
- Archive SHA-256: `8d2059c4fb52e6016c5b3ab5bc7e2643801f213e4e3a37641efa99d15c5e5427`
- Command: `scripts/submit_candidate.ps1`
- Upload: completed successfully
- Kaggle result: `400 Client Error` during `CreateSubmission`
- Submission ref: none
- Official score: none
- Decision: do not retry duplicate upload until Kaggle API behavior changes

## CLI 2.2.6 retry
- Used Kaggle CLI 2.2.6 directly.
- Upload completed, then CreateSubmission returned HTTP 400 again.
- No submission ref or score was created.

## Additional verification
- Kaggle CLI 2.2.6 debug retry also failed at `CreateSubmission` with HTTP 400.
- No new submission ref appeared in the submissions list.
- Public leaderboard snapshot remains Top 1 `37.85711`.
- Candidate remains ready and is not re-uploaded again in this turn.

## Controlled retry after script fix
- Guard successfully parsed the submissions list.
- Archive upload completed with the corrected CLI path.
- Kaggle again returned HTTP 400 from `CreateSubmission`.
- No submission ref or score was created.
