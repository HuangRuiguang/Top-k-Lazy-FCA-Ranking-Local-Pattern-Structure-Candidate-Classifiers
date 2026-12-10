# Test Macro-F1

Each entry gives the mean test Macro-F1 ± one sample standard deviation over five splits. The first FCA column uses the configuration with the highest validation Macro-F1 on each split. The second uses the same five-rule budget throughout.

| Dataset | Validation-selected FCA | Proposed, shared pool, k = 5 | Random forest |
|---|---|---|---|
| Raisin | 0.827 ± 0.034 | 0.545 ± 0.037 | 0.851 ± 0.005 |
| Voting | 0.917 ± 0.013 | 0.861 ± 0.008 | 0.945 ± 0.023 |
| German Credit | 0.570 ± 0.048 | 0.597 ± 0.054 | 0.650 ± 0.032 |