# Naive versus U-statistic subspace recovery for Gaussian 3-parity

A numerical study of Algorithm 1 in Damian, Lee and Bruna, "The Generative Leap: Sharp Sample Complexity for Efficiently Learning Gaussian Multi-Index Models" (arXiv 2506.05500v1). The paper has no experiments and no released code. This project implements its two spectral estimators fresh in NumPy, compares them on synthetic data under a protocol frozen before the run, and shows every seed on a static web page.

## Question

At Gaussian 3-parity with d = 30 and n = round(8 d^1.5) = 1315, does the U-statistic (which drops the diagonal, same-sample terms) recover the 3-dimensional index space with lower error than the naive estimator M_n = Phi Phi^T, by a median paired difference of at least 0.10 over 30 seeds?

## Finding

- Median over 30 paired seeds of naive error minus U-statistic error: 0.122, bootstrap 95% CI [0.091, 0.143]. The sealed target was met, so the verdict is supported.
- Control beside it: median error 0.648 for the naive estimator and 0.526 for the U-statistic, same samples, same eigenvector count, same metric ||Pi_hat minus Pi_star||_op. The U-statistic was lower in 30 of 30 seeds.
- Main limit: at n / d^1.5 = 8 the gap is flat from d = 20 (0.120) to d = 30 (0.122), so this shows a finite-d advantage and does not test the paper's d^(1/6) rate gap. The naive control was not tuned.

## What was reproduced, extended and built

- Reproduced: the paper's predicted n / d scaling on Gaussian 2-parity (both estimators at threshold of order d), on a 36-trial development slice; all 3 checks in BASELINE_FIDELITY.md were within tolerance.
- Extended and measured: 180 trials over 6 cells of Gaussian 3-parity (d in {10, 20, 30}, n / d^1.5 in {4, 8}, 30 seeds each), plus a mechanism check (Spearman 0.406 between the off-subspace diagonal term and the per-seed gap in the primary cell). Full numbers in FINDINGS.md and CLAIMS.md.
- The web page (website/) lets a reader pick a setting and a seed, compare two seeds, step through the 30 seeds and export one seed's record, which website/tools/check_export.py checks.

## Install and run

Needs uv and Node.js. From this folder:

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -m pytest -q -W ignore::RuntimeWarning tests
environment/.venv/bin/python -B -c "import sys; sys.path.insert(0, 'validate'); import validate_extension as v; v.OUT = sys.argv[1]; sys.exit(v.main())" "$(mktemp -d)/validation.json"
python3 validate/compare_rerun.py
```

The validator writes its record once and refuses to overwrite results/extension-validation.json, so a recheck writes to a temporary file as above.

The runners in scripts/ import the integrity module of a separate toolkit that is not part of this release, so the full extension run cannot be repeated from this release alone. The saved outputs in results/ and the validators above can be checked without it.

Site:

```
cd website
npm ci
npm run build
npm run check
npm run preview
```

`npm run preview` serves on 127.0.0.1. Set SITE_BASE to the path the host serves the site under before building.

## Evidence labels

- Extension numbers: actual local execution, locally frozen, separately implemented local validation (28 of 28 checks; 5 of 5 corrupted copies rejected), clean rerun (180 of 180 trials, maximum deviation 0.0).
- Site: locally QA checked (40 of 40 checks).
- Rerun on a second BLAS build, an independent reimplementation of the estimators and a novelty search: unrun.

## Limits

- Fresh implementation, not the authors' code; the validator checks outputs, not the estimator code.
- The primary cell was picked on 6 development seeds; the reported numbers use 30 fresh seeds.
- One label kernel (K(y, y') = y y'), only 3-parity, d up to 30. At n / d^1.5 = 4 the gap is near 0.
- The paper's rates are asymptotic with untracked constants.

## Licenses and credits

Our code is MIT (LICENSE). The paper is CC BY 4.0. See THIRD_PARTY_NOTICES.md and DATA_AND_LICENSES.md.

This project was built with help from AI coding tools; every number comes from runs recorded in results/. It is an independent study, not affiliated with or endorsed by the paper's authors or their institutions.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
