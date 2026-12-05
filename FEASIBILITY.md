# Feasibility

Checked 2026-12-02 on an Apple M4 Pro laptop, CPU only.

## Tools
- uv 0.11.31 (Homebrew), CPython 3.12.13 managed by uv (environment/.python-version pins 3.12).
- numpy 2.2.6, pytest 8.3.5 (environment/pyproject.toml). Full resolution in environment/uv.lock (sha256 01b1d1ed5a1ff973c2a44b0b99516161d4b11c5bcc14b9302de54d4ed6b36684) and environment/requirements.lock.txt (sha256 fffa8faaebed01923ab2aababcbd25cfee16d8df6a286043bd811361a83ff831).
- No npm and no release binaries are needed.

## Install commands used
```
cd environment
uv python pin 3.12
uv lock
uv sync
uv export --no-hashes --format requirements-txt > requirements.lock.txt
```
The virtual environment is 27 MB at environment/.venv.

## Pinned inputs
- Paper: arXiv 2506.05500v1 PDF sha256 5831f63dfb0d654c362f1ecdcee134be2c3f5e195fad6a28fc515b5e475febca, source sha256 2b4fa9cac468de3a8355f15e57b42288c640bbb2c79a756c7a218fba50cbc587 (SOURCES.md). No code or data to pin; all data are drawn from N(0, I_d) with fixed seeds.

## Preflight
- `environment/.venv/bin/python -m pytest -q -W ignore::RuntimeWarning tests`: 8 passed. The tests check the k = 2 closed-form diagonal and the k = 3 Hermite unfolding against brute force on small d, the U-statistic against an explicit i != j pair sum, the seal and overwrite refusals of the runner, and the verdict logic.
- Timing from the dev power check: 3-parity at d = 30, n = 1315 takes at most 0.92 s per trial. The sealed run is 6 cells x 30 seeds = 180 trials, estimated under 2 minutes.
- Memory: at d = 30 the k = 3 features are built in batches of 256 samples (256 x 30 x 900 floats, 55 MB).
