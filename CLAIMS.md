# Claims

Every sentence and number for the site or email, with its evidence. Paths are relative to this package.

## C1

At Gaussian 3-parity with d = 30 and n = 1315, the median over 30 paired seeds of naive error minus U-statistic error was 0.122, with a bootstrap 95% CI of [0.091, 0.143].

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d30_r8/median_diff; results/extension/analysis.json#/cells/d30_r8/ci95; results/extension/analysis.json#/cells/d30_r8/n_seeds; results/extension/analysis.json#/cells/d30_r8/n
- Display values: 3, 30, 1315, 0.122, 95%, 0.091, 0.143

## C2

The sealed target was a median of at least 0.10 with the CI lower bound above 0, and the verdict is supported.

- Label: locally frozen
- Evidence: PROTOCOL.md#Primary endpoint; results/extension/analysis.json#/primary_verdict; results/freeze.json
- Display values: 0.10, 0

## C3

Median error over 30 seeds: naive estimator 0.648, U-statistic 0.526.

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d30_r8/median_err_naive; results/extension/analysis.json#/cells/d30_r8/median_err_ustat
- Display values: 30, 0.648, 0.526

## C4

The U-statistic had the lower error in 30 of 30 seeds; with 0 of 30 discordant, below the sealed floor of 10, the sign count is not used as evidence.

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d30_r8/ustat_wins; results/extension/analysis.json#/cells/d30_r8/naive_wins; PROTOCOL.md#Analysis plan
- Display values: 30, 0, 10

## C5

The Spearman correlation across 30 seeds between the off-subspace anisotropic diagonal term and the paired error difference was 0.406, with no significance threshold set.

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d30_r8/spearman_aniso_vs_diff
- Display values: 30, 0.406

## C6

At n / d^1.5 = 8 the median gap was 0.075 [0.057, 0.106] at d = 10, 0.120 [0.084, 0.153] at d = 20 and 0.122 at d = 30.

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d10_r8/median_diff; results/extension/analysis.json#/cells/d10_r8/ci95; results/extension/analysis.json#/cells/d20_r8/median_diff; results/extension/analysis.json#/cells/d20_r8/ci95
- Display values: 1.5, 8, 0.075, 0.057, 0.106, 10, 0.120, 0.084, 0.153, 20, 0.122, 30

## C7

At n / d^1.5 = 4 the median gap was 0.004 [-0.004, 0.086] at d = 10, 0.006 [-0.002, 0.031] at d = 20 and 0.043 [0.016, 0.066] at d = 30.

- Label: actual local execution
- Evidence: results/extension/analysis.json#/cells/d10_r4/median_diff; results/extension/analysis.json#/cells/d10_r4/ci95; results/extension/analysis.json#/cells/d20_r4/median_diff; results/extension/analysis.json#/cells/d20_r4/ci95; results/extension/analysis.json#/cells/d30_r4/median_diff; results/extension/analysis.json#/cells/d30_r4/ci95
- Display values: 1.5, 4, 0.004, -0.004, 0.086, 10, 0.006, -0.002, 0.031, 20, 0.043, 0.016, 0.066, 30

## C8

180 of 180 trials finished with 0 non-finite errors.

- Label: actual local execution
- Evidence: results/extension-run.json; results/extension/analysis.json#/nonfinite_trials_excluded
- Display values: 180, 0

## C9

A validator that imports no project code passed 28 of 28 checks and rejected 5 of 5 corrupted copies of the trial file.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/checks; results/extension-validation.json#/corruption_tests
- Display values: 28, 5

## C10

A clean rerun in the same locked environment matched 180 of 180 trials with a maximum absolute deviation of 0.0 and the same verdict.

- Label: clean rerun
- Evidence: results/rerun.json#/rows_compared; results/rerun.json#/max_abs_deviation_trials; results/rerun.json#/rerun_primary/verdict
- Display values: 180, 0.0

## C11

The paper was read at quick depth: 12 of 38 pages read, 26 skimmed.

- Label: actual local execution
- Evidence: READ_COVERAGE.json
- Display values: 12, 38, 26

## C12

Not run: a rerun on a different BLAS build, an independent reimplementation of the estimators, and a novelty search.

- Label: unrun
- Evidence: PROTOCOL.md#Rerun tolerance; CONTINUATION.md
- Display values: none
