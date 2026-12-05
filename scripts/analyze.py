"""Primary and secondary analysis for PROTOCOL.md. Reads results/extension/trials.jsonl, writes results/extension/analysis.json once."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TIE_MARGIN = 0.03
TARGET = 0.10
BOOT = 10000


def spearman(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def analyze(rows, rng_seed=7):
    rng = np.random.default_rng(rng_seed)
    finite = [r for r in rows if np.isfinite(r["err_naive"]) and np.isfinite(r["err_ustat"])]
    cells = {}
    for r in finite:
        cells.setdefault((r["d"], r["ratio"]), []).append(r)
    out = {"cells": {}, "nonfinite_trials_excluded": len(rows) - len(finite)}
    for (d, ratio), rs in sorted(cells.items()):
        diff = np.array([r["err_naive"] - r["err_ustat"] for r in rs])
        boot = np.median(rng.choice(diff, size=(BOOT, diff.size)), axis=1)
        out["cells"][f"d{d}_r{ratio}"] = {
            "n_seeds": int(diff.size), "n": rs[0]["n"],
            "median_err_naive": float(np.median([r["err_naive"] for r in rs])),
            "median_err_ustat": float(np.median([r["err_ustat"] for r in rs])),
            "median_diff": float(np.median(diff)),
            "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
            "ustat_wins": int((diff > 0).sum()), "naive_wins": int((diff < 0).sum()),
            "spearman_aniso_vs_diff": spearman([r["aniso_perp"] for r in rs], diff),
        }
    p = out["cells"].get("d30_r8")
    if p is None:
        out["primary_verdict"] = "inconclusive: primary cell missing"
    elif p["ci95"][0] > 0 and p["median_diff"] >= TARGET:
        out["primary_verdict"] = "supported"
    elif p["ci95"][0] > 0:
        out["primary_verdict"] = "direction supported, below the 0.10 target"
    elif p["ci95"][0] >= -TIE_MARGIN and p["ci95"][1] <= TIE_MARGIN:
        out["primary_verdict"] = "tie"
    elif p["ci95"][1] < 0:
        out["primary_verdict"] = "refuted"
    else:
        out["primary_verdict"] = "inconclusive"
    return out


def main(root=ROOT):
    src = Path(root) / "results" / "extension" / "trials.jsonl"
    rows = [json.loads(line) for line in open(src)]
    result = analyze(rows)
    with open(Path(root) / "results" / "extension" / "analysis.json", "x") as f:
        json.dump(result, f, indent=1)
    return result


if __name__ == "__main__":
    print(json.dumps(main(), indent=1))
    sys.exit(0)
