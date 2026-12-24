# Submission workflow — 2026-12-25

Added `scripts/submit_candidate.ps1`. It resolves the explicit Kaggle CLI, computes the archive SHA-256, refuses duplicate archives, refuses new submissions while any prior submission is pending, and includes the hash in the Kaggle description.
