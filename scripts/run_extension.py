"""Sealed evaluation run (PROTOCOL.md). Refuses to start if the seal is broken or results already exist."""
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = ROOT.parents[1] / "toolkit"
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(TOOLKIT))
import leap  # noqa: E402
from prt import integrity  # noqa: E402

SEEDS = range(10000, 10030)
PRIMARY = (30, 8)
SECONDARY = [(10, 8), (20, 8), (10, 4), (20, 4), (30, 4)]
OUT = "results/extension"


def mechanism_stat(diag_over_n2, w):
    """Top eigenvalue of the anisotropic part of D / n^2 restricted to the complement of the true subspace."""
    d = w.shape[0]
    aniso = diag_over_n2 - np.trace(diag_over_n2) / d * np.eye(d)
    perp = np.eye(d) - w @ w.T
    return float(np.linalg.eigvalsh(perp @ aniso @ perp).max())


def trial(d, ratio, seed):
    n = int(round(ratio * d ** 1.5))
    rng = np.random.default_rng(seed)
    x, y, w = leap.sample_parity(n, d, 3, rng)
    est = leap.estimators(x, y, 3)
    rec = {"d": d, "k": 3, "ratio": ratio, "n": n, "seed": seed}
    for name in ("naive", "ustat"):
        rec[f"err_{name}"] = leap.subspace_error(leap.top_subspace(est[name], 3), w)
    rec["aniso_perp"] = mechanism_stat(est["diag_over_n2"], w)
    return rec


def main(root=ROOT):
    problems = integrity.check_seal(str(root))
    if problems:
        raise SystemExit(f"seal broken, refusing to run: {problems}")
    out_dir = Path(root) / OUT
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SystemExit(f"{out_dir} already has results, refusing to overwrite")
    cells = [PRIMARY] + SECONDARY
    with integrity.open_new(str(out_dir / "trials.jsonl")) as out:
        for d, ratio in cells:
            for seed in SEEDS:
                t0 = time.time()
                rec = trial(d, ratio, seed)
                rec["seconds"] = round(time.time() - t0, 4)
                out.write(json.dumps(rec) + "\n")
            integrity.append_progress(str(out_dir / "progress.jsonl"), {"cell": [d, ratio], "done": len(SEEDS), "t": time.time()})
    return os.path.join(OUT, "trials.jsonl")


if __name__ == "__main__":
    print(main())
