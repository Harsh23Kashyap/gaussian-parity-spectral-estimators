# Protocol: naive versus U-statistic subspace recovery for Gaussian 3-parity

## Status at registration

UNRUN; locally frozen on 2026-12-02 by `python3 -m prt seal` (results/freeze.json). The seal covers this file, src/leap.py, scripts/run_extension.py, scripts/analyze.py, tests/test_leap.py, tests/test_runner.py, environment/pyproject.toml, environment/uv.lock and environment/requirements.lock.txt. Before the seal, only the development slices in results/exposure-ledger.md were run (seeds 1000 to 1005 and 2000 to 2005).

## Question

At sizes a CPU laptop reaches (d up to 30), does the U-statistic of Algorithm 1 in arXiv 2506.05500v1 recover the index space of Gaussian 3-parity better than the naive estimator M_n = Phi Phi^T, as the paper's rates (order d^1.5 versus order d^(5/3)) predict, and does the gap come from the diagonal term the two estimators differ by?

## Hypothesis

At d = 30, n = round(8 d^1.5) = 1315, the median over seeds of err_naive minus err_ustat is at least 0.10. Mechanism: the estimators differ only by D / n^2 = sum_i phi_i phi_i^T / n^2; its isotropic part leaves eigenvectors unchanged, so the gap comes from its anisotropic part off the true subspace. Mechanism check: within the primary cell, the Spearman correlation across seeds between aniso_perp (largest eigenvalue of the anisotropic part of D / n^2 restricted to the complement of the true subspace) and the paired error difference is positive.

## Data

Synthetic only. X ~ N(0, I_d), W a random d x 3 orthonormal frame drawn per seed, y = sign(z1 z2 z3) with z = W^T X (src/leap.py, sample_parity). No external dataset.

## Evaluation cohort

Rule fixed now: seeds 10000 to 10029 (30 seeds) in every cell; each seed draws its own W and samples. Primary cell d = 30, n / d^1.5 = 8. Secondary cells: (d, ratio) in {(10, 8), (20, 8), (10, 4), (20, 4), (30, 4)}. The development slice (seeds 2000 to 2005, same cells plus ratios 1 and 2) was used before the seal to choose the primary cell and the cohort size; it is excluded from every reported number. Picking the cell on dev data favours a gap; fresh seeds are the only guard, and this is stated next to any result.

## Methods

For each seed: draw data, compute Phi = (1/n) sum y_i phi_i with phi_i the d x d^2 unfolding of the normalized Hermite tensor h_3(x_i), D = sum_i phi_i phi_i^T, naive = Phi Phi^T, U = (n^2 naive minus D) / (n (n minus 1)) (kernel K(y, y') = y y'). Take the top 3 eigenvectors of each and record ||Pi_hat minus Pi_star||_op. Code: scripts/run_extension.py, which checks the seal and refuses to write if results/extension/ already has files. Run command: `cd toolkit && python3 -m prt heavy -- <pkg>/environment/.venv/bin/python -W ignore::RuntimeWarning <pkg>/scripts/run_extension.py`, then `<pkg>/environment/.venv/bin/python <pkg>/scripts/analyze.py`.

## Control

The naive estimator M_n on the identical samples, with the same eigenvector count (3) and the same error metric. It is the comparator the paper names in Section 4 and uses the same information (same features, same labels); it is the only equally informed alternative at quick depth. No tuned or regularized naive variant is tested, which is a limit on how strong the control is.

## Primary endpoint

Median over the 30 primary seeds of err_naive minus err_ustat at d = 30, n = 1315. Numerical target: at least 0.10, with the bootstrap 95% CI lower bound above 0.

## Analysis plan

- Independent unit: the seed (one draw of W and n samples). No clustering; both estimators share each seed, so the analysis is paired.
- Method: median of paired differences, percentile bootstrap 95% CI over seeds, 10000 resamples, bootstrap seed 7 (scripts/analyze.py).
- Sample size: dev slice SD of the paired difference in the primary cell was 0.133 (6 seeds). A 95% CI half-width of 0.05 for the mean needs (1.96 x 0.133 / 0.05)^2 = 27.2 seeds, so 30 seeds clear that precision floor; the median's CI is about 1.25 times wider, near 0.06. Minimum detectable mean effect at 30 seeds, 80% power, two-sided 0.05: 2.8 x 0.133 / sqrt(30) = 0.068, below the 0.10 target.
- Discordant-pair floor: at least 10 of 30 seeds must differ in sign or the sign count is not reported as evidence; the errors are continuous, so ties are not expected. U-statistic wins and naive wins are both reported.
- Equivalence margin for a tie: the 95% CI lies inside plus or minus 0.03.
- Verdicts: supported (CI lower bound above 0 and median at least 0.10); direction supported, below target (CI above 0, median under 0.10); tie; refuted (CI upper bound below 0); otherwise inconclusive.
- Mechanism check: Spearman correlation of aniso_perp with the paired difference in the primary cell. Positive is consistent with the mechanism; at or below 0 means the gap is not explained by this measure, reported as such even if the endpoint is supported. No significance threshold is attached at 30 seeds; the value is reported with that caveat.
- Trials with a non-finite error are excluded and counted (analysis.json field nonfinite_trials_excluded).

## Secondary measures

- The same paired summary in the 5 secondary cells, to show whether the gap at ratio 8 grows from d = 10 to d = 30, as the d^(1/6) exponent gap predicts in direction. With 3 values of d this is descriptive only, not a rate estimate.
- Median error of each estimator per cell, and seconds per trial.

## Costs

180 trials, estimated under 2 minutes CPU from the dev timing (at most 0.92 s per trial at d = 30, n = 1315). Peak memory near 60 MB. No network, no GPU.

## Rerun tolerance

A clean rerun with the same seeds on the same lockfile must reproduce every err value to within 1e-8 (the code is deterministic given the seed). On a different BLAS build, primary median difference within 0.01 and the same verdict.

## Failure handling

A crash keeps results/extension/ as is with its progress.jsonl; the fix goes in AMENDMENT-1.md and the rerun writes a new directory results/extension-amend1/ after a new seal. Results are never overwritten. If the primary cell cannot run, the verdict is inconclusive, not a substitute cell.

## Validation scope

Validated before the seal: the k = 3 Hermite unfolding and the diagonal sum against brute force on d = 4, the U-statistic against an explicit i != j sum on n = 7, the runner's seal and overwrite refusals, and the verdict logic on synthetic rows (tests/, 8 tests). Not validated: behaviour at d above 30, any kernel other than y y', models other than 3-parity, and the paper's constants.

## Unrun

- The sealed extension: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python -W ignore::RuntimeWarning ./scripts/run_extension.py`
- The analysis: `./environment/.venv/bin/python ./scripts/analyze.py`
- A novelty search for prior numerical comparisons of these estimators.
