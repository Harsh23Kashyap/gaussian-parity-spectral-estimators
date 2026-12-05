# Findings: naive versus U-statistic subspace recovery for Gaussian 3-parity

Paper: Damian, Lee, Bruna, "The Generative Leap", arXiv 2506.05500v1. The paper has no experiments and no code. Everything below comes from a fresh NumPy implementation of its Algorithm 1 on synthetic data, run on one laptop CPU. Evidence label for the main numbers: actual local execution, locally frozen protocol, separately implemented local validation, clean rerun.

## Primary result

At Gaussian 3-parity with d = 30 and n = round(8 d^1.5) = 1315, the U-statistic recovered the 3-dimensional index space with lower error than the naive estimator. The median over 30 paired seeds of err_naive minus err_ustat was 0.122, with a bootstrap 95% CI of [0.091, 0.143]. The sealed target was a median of at least 0.10 with the CI lower bound above 0, so the verdict is supported. Error is ||Pi_hat minus Pi_star||_op on the top 3 eigenvectors.

## Control beside it

The control is the naive estimator M_n = Phi Phi^T, run on the same samples with the same eigenvector count and the same metric. Median error over 30 seeds: naive 0.648, U-statistic 0.526. The U-statistic had the lower error in 30 of 30 seeds. Only 0 of 30 seeds went the other way, which is below the sealed floor of 10 discordant seeds, so the sign count is reported but not used as evidence. No tuned or regularized naive variant was tested.

## Mechanism check

The two estimators differ only by the diagonal term D / n^2. Within the primary cell, the Spearman correlation across 30 seeds between aniso_perp (the largest eigenvalue of the anisotropic part of D / n^2 off the true subspace) and the paired error difference was 0.406. The sign is positive, as the mechanism predicts. No significance threshold was set at 30 seeds.

## Secondary cells (30 seeds each, median difference [95% CI])

- d = 10, n / d^1.5 = 8: 0.075 [0.057, 0.106]
- d = 20, n / d^1.5 = 8: 0.120 [0.084, 0.153]
- d = 10, n / d^1.5 = 4: 0.004 [-0.004, 0.086]
- d = 20, n / d^1.5 = 4: 0.006 [-0.002, 0.031]
- d = 30, n / d^1.5 = 4: 0.043 [0.016, 0.066]

At ratio 8 the gap rises from d = 10 (0.075) to d = 20 (0.120), then barely moves at d = 30 (0.122). With only 3 values of d this describes direction only and is not an estimate of the d^(1/6) exponent gap. At ratio 4, median errors of both estimators lie between 0.917 and 0.984 and the CIs for d = 10 and d = 20 include 0.

## Checks on the result

- 180 of 180 trials finished, 0 non-finite.
- An independent validator that imports no project code passed 28 of 28 checks, recomputing every cell's medians, CIs, win counts, Spearman values and the verdict within 1e-12. It rejected 5 of 5 deliberately corrupted copies of the trial file.
- A clean rerun in the same locked environment reproduced 180 of 180 trials with a maximum absolute deviation of 0.0 and the same verdict.

## What failed or stayed weak

- At ratio 4 the gap is small at every d, and at d = 10 and d = 20 it is not distinguishable from 0.
- The gap at ratio 8 does not grow from d = 20 to d = 30 (0.120 to 0.122), so these sizes give no visible sign of the d^(1/6) exponent gap. Constants and finite-d effects may dominate at d of 30 or below.
- NumPy 2.2.6 printed RuntimeWarnings from matmul with finite outputs. The cause was not traced, and runs pass -W ignore::RuntimeWarning.

## Limits

- The primary cell (d = 30, ratio 8) and the cohort size were chosen on 6 development seeds, which favours a gap. The reported numbers use 30 fresh seeds (10000 to 10029) that were not used in development.
- Only the label kernel K(y, y') = y y', only 3-parity, and only d up to 30 were tested.
- This is a reimplementation, not the authors' code, because none was released. The validator checks outputs, not the estimator code.
- The paper's rates are asymptotic with untracked constants. A finite-d gap is consistent with the paper but does not test its exponents.
- The paper was read at quick depth: 12 of 38 pages read, 26 skimmed.

## Unrun

- A rerun on a different BLAS build or machine (PROTOCOL.md "Rerun tolerance": primary median difference within 0.01 and the same verdict).
- An independent reimplementation of the two estimators.
- A novelty search for earlier numerical comparisons of these two estimators.
- Larger d, other kernels, and other multi-index models.
