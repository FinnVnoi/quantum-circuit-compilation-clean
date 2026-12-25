# Frontier dataset audit

Inspected `prvsiyan/vqcc-frontier-components` and its README. The advertised cheapest verified set has local empty-salt geometric mean `33.68099`, below the retained champion `33.94667`. Its DQI is `52c16613`, which is already known to be salt-sensitive. No submission was made.

The current Kaggle kernel search for `schur dqi`, `oz882`, and `private salt` produced no new candidate with a downloadable artifact and a score above the champion. Recent results are known forks or lower-scoring audits.
