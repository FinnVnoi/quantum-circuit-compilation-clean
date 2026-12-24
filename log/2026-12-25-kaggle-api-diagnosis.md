# Kaggle API diagnosis — 2026-12-25

- Installed CLI package is `kaggle 2.2.6`, while the executable used by PATH reports `2.2.5`.
- Retrying exp249 with the explicit 2.2.6 executable still uploads the archive and fails at `CreateSubmission` with HTTP 400.
- Existing submissions remain visible and complete. The failure is therefore after upload and is not caused by archive corruption.
- No submission ref or score was created.
