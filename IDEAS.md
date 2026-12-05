# Ideas

## Candidates

1. Finite-d check of the naive versus U-statistic separation for 3-parity, with a per-seed mechanism measure (the anisotropic part of the diagonal term sum_i phi_i phi_i^T / n^2 off the true subspace). Cost: about 2 minutes CPU. Chosen.
2. Leap-size-agnostic variant: increase k until outlier eigenvalues leave the sqrt(d^(k/2)/n) bulk, as the paper's remark suggests, and measure how often the procedure picks k = r for r-parity at n = 8 d^(r/2). Needs a bulk-edge rule the paper does not specify, so more design time than quick depth allows.
3. Measure the constant C(P, K) for 2-parity and 3-parity: the n / d^(k/2) at which median error crosses 0.5, at d from 10 to 200. Useful but descriptive, with no mechanism to test.

## Novelty check

Not searched (quick depth). The closest work met in the reading is the single-index generative exponent result the paper cites as Damian et al. 2024, which sets the d^(k*/2) rate for one index direction; the reading notes record no numerical estimator comparison there. Novelty of candidate 1 is therefore unchecked and is stated as such in every later file.

## Chosen hypothesis

At k = 3 (Gaussian 3-parity), d = 30, n = round(8 d^1.5) = 1315, the U-statistic of Algorithm 1 recovers the 3-dimensional index space with lower operator-norm subspace error than the naive estimator M_n = Phi Phi^T on the same samples, by a median paired difference of at least 0.10 over 30 seeds. Mechanism: the two estimators differ only by the diagonal term D / n^2 = sum_i phi_i phi_i^T / n^2; its isotropic part does not move eigenvectors, so any gap must come from its anisotropic part. Prediction that tells the mechanism apart: across seeds, the largest eigenvalue of the anisotropic part of D / n^2 restricted to the complement of the true subspace has positive Spearman correlation with the naive minus U-statistic error. Outcomes that can be told apart: gap and positive correlation (mechanism supported); gap with correlation at or below 0 (gap from something else, for example interaction with the signal direction); no gap (tie or refuted per PROTOCOL.md).
