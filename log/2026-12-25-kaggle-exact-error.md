# Kaggle exact error body — 2026-12-25

Direct interception of the Kaggle SDK response returned:

`Submission not allowed: Your team has used its daily Submission allowance (5) today, please try again tomorrow UTC (6.8 hours from now).`

This explains the HTTP 400 from `CreateSubmission`. The archive upload and candidate are valid. The account has 50 historical completed submissions, while the active blocker is the daily team allowance of five submissions.
