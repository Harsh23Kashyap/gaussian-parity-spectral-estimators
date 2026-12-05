# Substance

## What an expert learns

At Gaussian 3-parity with d = 30 and n = 1315, dropping the diagonal terms (the U-statistic) lowers subspace error by a median of 0.122 (95% CI [0.091, 0.143], 30 paired seeds) against the naive Phi Phi^T, and the per-seed gap correlates with the off-subspace diagonal term (Spearman 0.406), but the gap at n / d^1.5 = 8 is flat from d = 20 (0.120) to d = 30 (0.122), so these sizes show a finite-d advantage, not the d^(1/6) rate gap.

## Strongest objection

The naive control is untuned: one could shrink or subtract an estimate of the isotropic diagonal and recover most of the gap at no cost, so the result may say that the raw naive estimator is poor at small n rather than that the U-statistic's rate is better. In addition, the primary cell was picked on 6 development seeds, the rates in the paper are asymptotic with untracked constants, and only d of 30 or below and one kernel were tested.

## Auditor verdict
Accept. All 12 claims in claims.json trace to results files whose values match (checked by script against analysis.json, extension-validation.json, rerun.json and READ_COVERAGE.json). The objection above stands and is stated on the site and in FINDINGS.md: the naive control is untuned and the primary cell was picked on dev seeds, so the result is a finite-d advantage at d = 30, n = 1315, not a rate test; at n / d^1.5 = 4 the CIs at d = 10 and d = 20 include 0. Not parked as thin: the sealed primary endpoint was met on 30 fresh seeds and survived an independent validator (28 of 28) and a clean rerun (180 of 180).
