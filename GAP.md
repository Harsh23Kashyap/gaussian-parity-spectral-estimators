# Gap

Paper: Damian, Lee, Bruna, "The Generative Leap", arXiv 2506.05500v1. Read at quick depth: 12 of 38 pages read, 26 skimmed.

## Demonstrated

The paper proves, with no experiments, that for a Gaussian multi-index model (X ~ N(0, I_d), label depending on X only through an r-dimensional projection, r fixed) the index space can be recovered to error eps from n >= C(P, K)[d^(k*/2)/eps + d/eps^2] samples, where k* is the generative leap exponent (Theorem 3). It also gives matching low-degree and SQ lower bounds. The estimator is a Hermite-tensor U-statistic with a PSD label kernel (Algorithm 1), run once per leap (Algorithm 2). Assumptions: isotropic Gaussian inputs, known leap sizes and dimensions, constants C(P, K) not tracked. Section 4 states that the naive estimator M_n = Phi Phi^T, which keeps the i = j terms, needs n of order d^(1 v (2k-1)/3). Proposition 4 gives k* = r for Gaussian r-parity.

## Reproducible here

- Algorithm 1 on Gaussian 2-parity and 3-parity, written fresh in NumPy (src/leap.py), with the U-statistic and the naive estimator computed from the same samples. The paper releases no code or outputs, so this is a reimplementation, not a replay.
- Development slice already run (2-parity, d in {20, 40}, 6 seeds per cell): both estimators improve with n / d and the curves line up across d (BASELINE_FIDELITY.md).
- 3-parity at d up to 30 and n up to 8 d^1.5 runs in under 1 second per trial on this laptop.
- Not reproducible here: the lower bounds, multi-leap models with r above 3, and any statement about large d, since d stops at 30 for k = 3.

## Weakness

The claimed separation between the U-statistic (order d^(k/2)) and the naive estimator (order d^((2k-1)/3)) is stated without any numerical check, and for k = 2 the two rates coincide, so the separation only exists from k = 3 on. At k = 3 the exponent gap is d^(1/6), which is a factor of 1.76 at d = 30. Whether the gap is visible at sizes a CPU can reach, and whether it comes from the diagonal term the paper names, is open. The constants C(P, K) are also untracked, so the finite-d threshold is unknown.

## Prior work

- The paper itself handles the single-index case through prior work it cites as Damian et al. 2024 (generative exponent, n of order d^(1 v k*/2)). That result does not compare the naive and U-statistic estimators numerically either, as far as the reading notes record.
- No later work was searched (quick depth). Whether a numerical comparison of these two estimators exists elsewhere is unknown.

## Outcomes

- Useful: at k = 3, d = 30, n = 8 d^1.5, the U-statistic has lower subspace error than the naive estimator by a median of at least 0.10 over 30 paired seeds, with a bootstrap 95% CI above 0, and the per-seed gap tracks the size of the naive estimator's diagonal term off the true subspace.
- Tie: the 95% CI of the median paired difference sits inside plus or minus 0.03.
- Failure: the CI sits below 0 (naive better), or the gap appears but does not track the diagonal term, which would mean the stated mechanism is not what separates them at this size.
