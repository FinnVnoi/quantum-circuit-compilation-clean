# DQI multiseed audit

The public paired-shot study tested three older DQI artifacts across 40 deterministic seeds with 102,400 shots per seed. The study found discordant failures across the files. The aggregate report recorded 26 failed shots for `a245d193`, 33 for `52c16613`, and 2 for `3bfc0146`, with 29 discordant seeds.

These files are not robust replacements for the current champion DQI `f49a1192`. No submission was made. A candidate must pass a meaningful multiseed or private-salt screen before consuming Kaggle quota.

The new `deb7a173` DQI already demonstrated the same risk in an official submission, scoring `33.89501` despite a clean local default run.

## Parsed study summary

{
  "3bfc0146": {
    "runs": 3,
    "value_errors": 2,
    "phase_errors": 0,
    "zero_error_runs": 1,
    "min_score": 305026988429.46027
  },
  "52c16613": {
    "runs": 40,
    "value_errors": 24,
    "phase_errors": 9,
    "zero_error_runs": 17,
    "min_score": 304968076564.4295
  },
  "a245d193": {
    "runs": 40,
    "value_errors": 26,
    "phase_errors": 0,
    "zero_error_runs": 23,
    "min_score": 304620479424.92
  }
}
