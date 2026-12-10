# Top-k Lazy FCA

Ordered Sets in Data Analysis 2026_Homework Project

How many rules does a classifier need to explain one prediction? This project compares budgets of 1, 3, 5 and 10 rules with a reference that retains all candidates. Raisin uses numerical intervals, Congressional Voting Records uses sets of voting attributes, and German Credit combines both representations.

The [notebook](main.ipynb) walks through the experiment. The [method notes](LITERATURE_ALIGNMENT.md) explain the ranking formulas and their sources. The [reports folder](reports/) contains the Word report and five worked examples per dataset.

## Results

Mean test Macro-F1 over five splits for validation-selected FCA was 0.827 on Raisin, 0.917 on Voting and 0.570 on German Credit. See the [results table](reports/RESULTS.md) and [supplementary comparisons](reports/SUPPLEMENT.txt).

For each split, the validation search covered 89 FCA configurations and four settings per baseline. The baselines were logistic regression, a decision tree, k-nearest neighbors and a random forest. Baseline tuning, the comparison of unknown-vote treatments and the training-order analysis were added after reviewing test results. These comparisons are exploratory.

## Setup

Run the following PowerShell commands from the project root on Windows. The datasets are included in `data/`. For a new environment, use Python 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

## Check the installation

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe run.py --quick
```

The quick run uses a small sample and writes to `results/quick_grouped/`.

## Reproduce the experiments

The full run writes to `results/full_grouped/`. Run it before the analyses that read saved splits and predictions. Rerunning these commands replaces the corresponding outputs.

```powershell
.\.venv\Scripts\python.exe run.py --seeds 5
.\.venv\Scripts\python.exe -m analysis.eda
.\.venv\Scripts\python.exe -m analysis.stability
.\.venv\Scripts\python.exe -m analysis.extensions
.\.venv\Scripts\python.exe -m analysis.benchmark
.\.venv\Scripts\python.exe -m analysis.diagnostics
.\.venv\Scripts\python.exe -m analysis.compactness
.\.venv\Scripts\python.exe -X utf8 -m analysis.finalize
.\.venv\Scripts\python.exe -X utf8 -m analysis.audit_current
```

## Code and output files

- [FCA classifier](src/model.py) generates, ranks and selects rules, then combines their votes.
- [Baseline models](src/baselines.py) fit preprocessing steps on the training data and select model settings by validation Macro-F1.
- [Data splits](src/splits.py) keep identical feature records together in the grouped experiment.
- [Main results](results/full_grouped/metrics.csv) contain 1,395 rows across three datasets and five splits.
- [Validation scores](results/full_grouped/baseline_validation.csv) and [test predictions](results/full_grouped/baseline_predictions.csv) document baseline selection and evaluation.
- [Unknown votes](results/full_grouped/voting_explicit.csv) and [training order](results/full_grouped/order_sensitivity.csv) record the two diagnostic comparisons.
- [Experiment summary](results/full_grouped/current_status.txt) reports the audited scores. Baseline timings include validation search, while FCA timings cover candidate generation, selection and voting on test queries.

## Reproduce the figures

Run this command from the project root using the saved five-split results.

```powershell
.\.venv\Scripts\python.exe -m analysis.plot_results
```

[The plotting script](analysis/plot_results.py) writes nine PNG files to [results/figures](results/figures/). It reads the saved metrics, stability summaries, extension results, tree paths and benchmark timings without fitting models. Rerunning the command replaces these nine figures and leaves the original F1 curves in `results/full_grouped/` unchanged.

The baseline comparison uses validation-selected settings. The pool comparison fixes k at 10. The candidate count plot compares all candidates with up to five retained rules. The ablation, constraint, abstention and compactness figures use a shared pool with k = 5. Voting omits unknown attributes in these comparisons. Error bars show one sample standard deviation over five splits.
