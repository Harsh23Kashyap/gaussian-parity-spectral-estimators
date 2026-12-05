# Environment

Needs uv (https://docs.astral.sh/uv/) and nothing else; uv downloads CPython 3.12.

```
cd environment
uv sync --frozen
cd ..
environment/.venv/bin/python -m pytest -q -W ignore::RuntimeWarning tests
```

`uv sync --frozen` installs exactly the versions in uv.lock (numpy 2.2.6, pytest 8.3.5). Without uv, `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.lock.txt` gives the same versions without hash checks.

The runners in scripts/ import the toolkit's `prt.integrity` module for seal checks and receipts; the toolkit sits two directories above the package.
