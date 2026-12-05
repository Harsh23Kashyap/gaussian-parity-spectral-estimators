# Baseline fidelity

Written 2026-12-02 before any baseline run. Reported, Ours and Tolerance were fixed first; Verdict is appended after the run.

## Reported

The paper (arXiv 2506.05500v1) reports no figures, tables or empirical numbers and releases no code, outputs or checkpoints, so there is nothing to replay. The reported result is a rate. Corollary 1 and Theorem 3: the U-statistic of Algorithm 1 recovers the index space to error eps once n >= C(P, K)[d^(k/2)/eps + d/eps^2]. Section 4: the naive estimator M_n = Phi Phi^T needs n of order d^(1 v (2k-1)/3). Proposition 4: Gaussian r-parity has leap exponent k* = r. For 2-parity both estimators therefore have threshold of order d; for 3-parity the U-statistic needs order d^1.5 and the naive estimator order d^(5/3).

## Ours

- Fresh NumPy implementation (src/leap.py), not the authors' code. Kernel K(y, y') = y y', which is the only kernel choice that matters for binary labels up to an affine map (paper footnote in Section 4).
- Development slice only: Gaussian 2-parity at d in {20, 40}, n / d in {2, 8, 32}, 6 seeds each (seeds 1000 to 1005). No 3-parity run before the seal.
- Small d, so constants and log factors are visible; the slice checks the ordering and the scaling direction only.
- Endpoint: subspace error ||Pi_hat - Pi_star||_op, median over seeds.

## Tolerance

The baseline counts as reproduced if all three hold on the slice:
1. For each estimator and each d, median error decreases as n / d goes from 2 to 32 (6 seeds per cell).
2. At n / d = 32, median U-statistic error is below 0.5 for both d.
3. At a fixed n / d, median U-statistic error at d = 40 is within 0.15 of the value at d = 20 (curves line up in n / d, the d^(k/2) = d scaling for k = 2).
Any failure of 1 or 2 is a discrepancy that blocks the extension design; a failure of 3 alone is recorded and the extension keeps its own scaling check.

## Verdict

Run 2026-12-02, actual local execution, 36 trials in 0.26 s wall time (receipt results/receipts/baseline-dev.json.gz, output results/baseline-dev.jsonl).

Median subspace error over 6 seeds per cell (naive, U-statistic):

- d = 20: n / d = 2: 0.960, 0.957; n / d = 8: 0.561, 0.537; n / d = 32: 0.295, 0.289.
- d = 40: n / d = 2: 0.989, 0.985; n / d = 8: 0.637, 0.606; n / d = 32: 0.323, 0.317.

Check 1 (error falls with n / d): holds in 4 of 4 estimator and d series. Check 2 (U-statistic below 0.5 at n / d = 32): 0.289 and 0.317, holds. Check 3 (d = 40 within 0.15 of d = 20 at each n / d): gaps 0.028, 0.069, 0.028, holds. Verdict: within tolerance. The slice confirms the reported ordering only in its k = 2 form, where both estimators share the order d threshold and the paper predicts no separation; the separation itself is the subject of PROTOCOL.md.

NumPy 2.2.6 printed RuntimeWarning (divide by zero, overflow, invalid value) from matmul in src/leap.py during this run, while all 36 recorded errors are finite. A plain 20 x 20 matmul with warnings set to errors raised nothing. The cause was not traced; later dev runs pass `-W ignore::RuntimeWarning` and every trial value is checked for finiteness by the analysis inputs.
