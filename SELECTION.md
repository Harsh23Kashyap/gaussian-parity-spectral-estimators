# Paper selection

Checked: 2026-12-02. Depth: quick. Two candidates shortlisted; the first passed the feasibility gate, so the second was not scored.

## Candidate 1: The Generative Leap: Sharp Sample Complexity for Efficiently Learning Gaussian Multi-Index Models

- Venue and year: arXiv preprint 2506.05500v1, 5 June 2025. No journal reference on the arXiv record.
- Authors: Alex Damian (PACM, Princeton University), Jason D. Lee (Electrical and Computer Engineering, Princeton University), Joan Bruna (Courant Institute and Center for Data Science, New York University). Bruna is last of 3 authors. Affiliations taken from the author block of the arXiv source.
- Open access: https://arxiv.org/abs/2506.05500v1, paper license CC BY 4.0 (arXiv record).
- Code: none released. The paper has no experiments, figures or tables. A reproduction is a fresh NumPy implementation of Algorithm 1 (single-leap Hermite kernel U-statistic), written for this package.
- Data: synthetic Gaussian inputs drawn by the experiment; no dataset or data license involved.

### Feasibility gate
- Authorship: pass (verified on arXiv metadata and source author block).
- Access: pass (arXiv PDF and LaTeX source, CC BY 4.0).
- Artifact: pass with a caveat. No upstream code, so there is nothing to license or compile; the estimator is a few dozen lines of NumPy (Hermite tensor of order k, flatten to d x d^(k-1), sum over pairs i != j).
- Data: pass (synthetic).
- Compute fit: pass. For Gaussian 2-parity, phi(x) is a d x d matrix and the U-statistic is computable in O(n d^2) with the diagonal term in closed form; d from 25 to 200 and n up to about 20 d fits in seconds. For 3-parity, phi(x) is d x d^2; d up to about 30 and n up to a few multiples of d^1.5 keeps memory under 1 GB. Conservative estimate for the primary sweep: under 10 minutes on a CPU laptop, so under 30 minutes counting a clean rerun.
- Scale: pass. The claim is a rate in d (recovery once n is of order d^(k*/2)), so it can be tested at small d by checking whether recovery curves line up when plotted against n / d^(k/2). Small d makes constants and log factors visible, which is a limit to state next to any result.
- Gate result: PASS.

### Substance scores
- Scientific value (30): 24. Sharp sample complexity for agnostic subspace recovery in any Gaussian multi-index model; the paper itself has no numerical check of the rate.
- Centrality (25): 22. Bruna's core area (mathematical foundations of learning, high-dimensional statistics).
- Headroom (20): 16. The paper notes the constant C(P, K) is not fine-grained and the naive estimator M_n only reaches d^((2k-1)/3); both are testable gaps.
- Scale invariance (15): 12. The predicted threshold is a power of d, testable at small d, though small d blurs constants.
- Application and fit (10): 7. Pure NumPy, synthetic, no toolchain.
- Total: 81 of 100.

## Candidate 2: On Single Index Models beyond Gaussian Data

- Venue and year: arXiv preprint 2307.15804v2, updated 25 October 2023.
- Authors: Joan Bruna, Loucas Pillaud-Vivien, Aaron Zweig (arXiv metadata). Bruna is first of 3. Affiliations not checked.
- Open access: https://arxiv.org/abs/2307.15804v2, paper license CC BY 4.0 (arXiv record).
- Code and data: not checked.
- Feasibility gate: not run, because candidate 1 passed first.
- Substance scores: not scored.

## Chosen paper

Winner: Candidate 1, "The Generative Leap" (arXiv 2506.05500v1). It passed every gate item with pip-installable NumPy and synthetic data, and its main theorem predicts a sample-complexity rate that a CPU sweep over d can test. The proposed primary experiment: Gaussian 2-parity and 3-parity, U-statistic estimator versus the naive estimator M_n = Phi Phi^T, subspace error against n / d^(k/2) for several d. Status: proposed, unrun.
