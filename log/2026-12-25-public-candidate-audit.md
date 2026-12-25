# Public candidate audit after exp-251

## Candidates inspected

- `damoonshahhosseini/vqcc-six-wire-cache-dqi-sensitivity-fork`
  - Archive SHA-256 `26582a85eedc9fdc6a20ea57cd2cb59cc401d06e8544e8138c79beded4cd3ea6`.
  - The verifier reported two DQI value errors and local score `33.85109396988106`.
  - The zero-error theoretical line `33.946753` is not usable because the submitted artifact is not zero-error.

- `damoonshahhosseini/qcc-past-one-norm-kink-v39-fork`
  - Uses known inverse `064a11bf`, DQI `f49a1192`, and chemistry `c51abff3`.
  - Local geometric mean `33.94659890236871`, below the official champion `33.94667`.
  - No submission made.

- `darkgobelin/qc-dqi-profile`
  - Profiles DQI `e00da5662992`. Empty and three salt panels pass, but four of eight panels have value errors.
  - It is not a robust replacement for the champion DQI.

- `damoonshahhosseini/vqcc-verified-33-94667-fork`
  - Reuses champion DQI `f49a1192` and existing components. No new component with a verified score advantage was found.

## Decision

No additional submission was made from these candidates. The current official champion remains `33.94667`, with exp-249, exp-250, and exp-251 independently tying that score. The next useful search needs a genuinely new zero-error DQI or a lower-cost chemistry/inverse component rather than another packaging permutation.
