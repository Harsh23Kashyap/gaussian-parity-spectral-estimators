# tests

8 pytest tests. test_leap.py (4): closed forms against brute force, an unbiased Hermite k = 3 moment, subspace error bounds, and recovery of 2-parity at large n. test_runner.py (4): the runner refuses a broken seal and existing results, trial fields, and analysis verdicts. Run from the package folder:

```
environment/.venv/bin/python -m pytest -q -W ignore::RuntimeWarning tests
```
