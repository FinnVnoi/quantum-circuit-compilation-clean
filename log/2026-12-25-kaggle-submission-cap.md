# Kaggle submission cap evidence — 2026-12-25

- The authenticated API returns exactly 50 completed submissions for this competition.
- The oldest listed submission is `59692539` from 2026-12-11 and the newest is `60401238` from 2026-12-24.
- New archives upload, but `CreateSubmission` returns HTTP 400 and no ref after the 50th completed submission.
- This is consistent with a competition submission cap. The API does not expose a human-readable error body through the CLI.
- No more uploads should be attempted unless an existing submission is removed, the competition rules change, or Kaggle support lifts the cap.
