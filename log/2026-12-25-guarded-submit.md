# Guarded submit run — 2026-12-25

The guarded workflow correctly resolved the candidate and uploaded exp249, then Kaggle returned HTTP 400 at `CreateSubmission`. No submission ref or score was created.
