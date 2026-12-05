# scripts

- baseline_dev.py, power_dev.py: development slices run before the seal (seeds 1000 to 1005 and 2000 to 2005).
- run_extension.py, analyze.py: the sealed extension run and its analysis. Both are sealed; run_extension.py refuses to start if the seal is broken or results already exist.
- rerun_clean.py: the clean rerun into results/rerun-1/extension, calling the sealed runner and analysis unchanged.

The runners import the integrity module of the toolkit two folders up, which is not part of the public release.
