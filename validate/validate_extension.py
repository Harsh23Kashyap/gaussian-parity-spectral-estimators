"""Independent validator for results/extension (PROTOCOL.md).

Reads only raw outputs, receipts, results/freeze.json and the rules in PROTOCOL.md. Imports no project code.
Usage: <venv python> -B validate/validate_extension.py   (writes results/extension-validation.json once)
"""
import copy
import gzip
import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TRIALS = "results/extension/trials.jsonl"
ANALYSIS = "results/extension/analysis.json"
PROGRESS = "results/extension/progress.jsonl"
RECEIPT_ANALYSIS = "results/receipts/analysis.json.gz"
FREEZE = "results/freeze.json"
OUT = "results/extension-validation.json"

# Rules copied from PROTOCOL.md
SEEDS = list(range(10000, 10030))
CELL_ORDER = [(30, 8), (10, 8), (20, 8), (10, 4), (20, 4), (30, 4)]  # primary first, then secondary as listed
DEV_SEEDS = set(range(1000, 1006)) | set(range(2000, 2006))
K = 3
TARGET = 0.10
TIE = 0.03
BOOT = 10000
BOOT_SEED = 7
TOL = 1e-12


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ranks(v):
    """Average ranks, written here rather than taken from the producer."""
    v = np.asarray(v, dtype=float)
    order = np.argsort(v, kind="mergesort")
    r = np.empty(v.size)
    i = 0
    while i < v.size:
        j = i
        while j + 1 < v.size and v[order[j + 1]] == v[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ra, rb = ra - ra.mean(), rb - rb.mean()
    return float((ra * rb).sum() / np.sqrt((ra ** 2).sum() * (rb ** 2).sum()))


def verdict(med, lo, hi):
    if lo > 0 and med >= TARGET:
        return "supported"
    if lo > 0:
        return "direction supported, below the 0.10 target"
    if lo >= -TIE and hi <= TIE:
        return "tie"
    if hi < 0:
        return "refuted"
    return "inconclusive"


def content_checks(rows, reported):
    """Checks that need only the rows and the reported analysis; no hashes."""
    checks = []

    def add(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    add("row count is 180 (6 cells x 30 seeds)", len(rows) == 180, f"{len(rows)} rows")
    expected_order = [(d, r, s) for d, r in CELL_ORDER for s in SEEDS]
    got_order = [(x.get("d"), x.get("ratio"), x.get("seed")) for x in rows]
    add("rows in protocol run order (cell order, then seed)", got_order == expected_order)
    keys = set(got_order)
    add("no duplicate (d, ratio, seed)", len(keys) == len(rows))
    add("membership: each cell has exactly seeds 10000 to 10029",
        all(sorted(s for dd, rr, s in got_order if (dd, rr) == c) == SEEDS for c in CELL_ORDER))
    add("split: no dev seed in the cohort", not any(s in DEV_SEEDS for _, _, s in got_order))
    add("identity: n = round(ratio * d^1.5) and k = 3 in every row",
        all(x["n"] == int(round(x["ratio"] * x["d"] ** 1.5)) and x["k"] == K for x in rows))
    finite = [x for x in rows if np.isfinite(x["err_naive"]) and np.isfinite(x["err_ustat"])]
    add("non-finite count matches analysis.json", len(rows) - len(finite) == reported.get("nonfinite_trials_excluded"),
        f"{len(rows) - len(finite)} non-finite")
    # paper metric: operator norm of a difference of two rank-3 projectors lies in [0, 1]
    add("errors lie in [0, 1] (projector difference operator norm)",
        all(0 <= x["err_naive"] <= 1 + 1e-12 and 0 <= x["err_ustat"] <= 1 + 1e-12 for x in finite))

    recomputed = {}
    rng = np.random.default_rng(BOOT_SEED)
    cell_rows = {}
    for x in finite:
        cell_rows.setdefault((x["d"], x["ratio"]), []).append(x)
    rep_cells = reported.get("cells", {})
    add("analysis.json lists the same 6 cells", set(rep_cells) == {f"d{d}_r{r}" for d, r in CELL_ORDER})
    for (d, r) in sorted(cell_rows):  # same cell order and rng stream as the protocol's single bootstrap seed
        rs = cell_rows[(d, r)]
        name = f"d{d}_r{r}"
        diff = np.array([x["err_naive"] - x["err_ustat"] for x in rs])
        boot = np.median(rng.choice(diff, size=(BOOT, diff.size)), axis=1)
        mine = {
            "n_seeds": int(diff.size), "n": rs[0]["n"],
            "median_err_naive": float(np.median([x["err_naive"] for x in rs])),
            "median_err_ustat": float(np.median([x["err_ustat"] for x in rs])),
            "median_diff": float(np.median(diff)),
            "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
            "ustat_wins": int((diff > 0).sum()), "naive_wins": int((diff < 0).sum()),
            "spearman_aniso_vs_diff": spearman([x["aniso_perp"] for x in rs], diff),
        }
        recomputed[name] = mine
        rep = rep_cells.get(name, {})
        bad = []
        for k, v in mine.items():
            rv = rep.get(k)
            if isinstance(v, list):
                if rv is None or any(abs(a - b) > TOL for a, b in zip(v, rv)):
                    bad.append(k)
            elif rv is None or abs(v - rv) > TOL:
                bad.append(k)
        add(f"{name}: recomputed counts, medians, CI, wins and Spearman match", not bad, ",".join(bad))
        add(f"{name}: wins + losses = n_seeds (no ties)", mine["ustat_wins"] + mine["naive_wins"] == mine["n_seeds"])
    p = recomputed.get("d30_r8")
    if p:
        v = verdict(p["median_diff"], *p["ci95"])
        add("primary verdict recomputed from the protocol rules matches", v == reported.get("primary_verdict"), v)
        # bootstrap seed sensitivity: a second seed must give the same verdict
        diff = np.array([x["err_naive"] - x["err_ustat"] for x in cell_rows[(30, 8)]])
        b2 = np.median(np.random.default_rng(12345).choice(diff, size=(BOOT, diff.size)), axis=1)
        lo2, hi2 = float(np.quantile(b2, 0.025)), float(np.quantile(b2, 0.975))
        add("primary verdict unchanged with bootstrap seed 12345", verdict(p["median_diff"], lo2, hi2) == v,
            f"CI [{lo2:.4f}, {hi2:.4f}]")
    else:
        add("primary cell d30_r8 present", False)
    return checks, recomputed


def hash_checks(trials_bytes, analysis_obj):
    checks = []
    rec = json.loads(gzip.open(ROOT / RECEIPT_ANALYSIS).read())
    want = {Path(k).as_posix().split("/study-119/")[-1]: v for k, v in rec["input_sha256"].items()}
    got = hashlib.sha256(trials_bytes).hexdigest()
    checks.append({"name": "trials.jsonl sha256 equals the hash in the analysis receipt",
                   "ok": got == want.get(TRIALS), "detail": got})
    checks.append({"name": "analysis.json equals the analysis receipt stdout",
                   "ok": json.loads(rec["stdout"]) == analysis_obj, "detail": ""})
    checks.append({"name": "analysis receipt exit code 0", "ok": rec["returncode"] == 0, "detail": ""})
    freeze = json.loads((ROOT / FREEZE).read_text())
    stale = [f for f, h in freeze["files"].items() if sha256(ROOT / f) != h]
    checks.append({"name": "sealed files unchanged since freeze.json", "ok": not stale, "detail": ",".join(stale)})
    prog = [json.loads(line) for line in (ROOT / PROGRESS).read_text().splitlines() if line.strip()]
    checks.append({"name": "progress.jsonl: 6 cells, 30 done each, protocol order",
                   "ok": [tuple(p["cell"]) for p in prog] == CELL_ORDER and all(p["done"] == 30 for p in prog),
                   "detail": f"{len(prog)} lines"})
    return checks


def validate(trials_bytes, analysis_obj):
    rows = [json.loads(line) for line in trials_bytes.decode().splitlines() if line.strip()]
    c1, recomputed = content_checks(rows, analysis_obj)
    c2 = hash_checks(trials_bytes, analysis_obj)
    checks = c2 + c1
    return all(c["ok"] for c in checks), checks, recomputed, all(c["ok"] for c in c1)


def corruptions(trials_bytes, analysis_obj):
    rows = [json.loads(line) for line in trials_bytes.decode().splitlines() if line.strip()]
    prim = [i for i, x in enumerate(rows) if (x["d"], x["ratio"]) == (30, 8)]
    diffs = [rows[i]["err_naive"] - rows[i]["err_ustat"] for i in prim]
    med_i = prim[int(np.argsort(diffs)[len(diffs) // 2])]

    def dump(rs):
        return "".join(json.dumps(x) + "\n" for x in rs).encode()

    tests = []
    r = copy.deepcopy(rows)
    random.Random(1).shuffle(r)
    tests.append(("reorder: shuffle all 180 rows", dump(r)))
    r = copy.deepcopy(rows)
    r[med_i]["err_ustat"] += 0.02
    tests.append(("score change: +0.02 on err_ustat of the primary median row", dump(r)))
    r = copy.deepcopy(rows)
    r[prim[0]]["seed"] = 2000
    tests.append(("membership change: primary seed 10000 replaced by dev seed 2000", dump(r)))
    r = copy.deepcopy(rows)
    del r[prim[-1]]
    tests.append(("membership change: drop one primary row", dump(r)))
    r = copy.deepcopy(rows)
    x = r[prim[3]]
    x["err_naive"], x["err_ustat"] = x["err_ustat"], x["err_naive"]
    tests.append(("label flip: swap naive and ustat errors in one primary row", dump(r)))
    out = []
    for name, data in tests:
        try:
            passed, _, _, content_ok = validate(data, analysis_obj)
        except Exception as exc:  # a crash on corrupted input counts as rejection, recorded as such
            passed, content_ok = False, False
            name += f" (validator raised {type(exc).__name__})"
        out.append({"name": name, "rejected": not passed, "rejected_without_hash_checks": not content_ok})
    return out


def main():
    out_path = ROOT / OUT
    trials_bytes = (ROOT / TRIALS).read_bytes()
    analysis_obj = json.loads((ROOT / ANALYSIS).read_text())
    passed, checks, recomputed, _ = validate(trials_bytes, analysis_obj)
    ct = corruptions(trials_bytes, analysis_obj)
    p = recomputed.get("d30_r8", {})
    record = {
        "validator": "validate/validate_extension.py",
        "inputs": {TRIALS: sha256(ROOT / TRIALS), ANALYSIS: sha256(ROOT / ANALYSIS),
                   PROGRESS: sha256(ROOT / PROGRESS), RECEIPT_ANALYSIS: sha256(ROOT / RECEIPT_ANALYSIS),
                   FREEZE: sha256(ROOT / FREEZE)},
        "passed": passed and all(t["rejected"] for t in ct),
        "checks": checks,
        "corruption_tests": ct,
        "recomputed": {"primary_endpoint": p.get("median_diff"), "primary_ci95": p.get("ci95"),
                       "primary_verdict": verdict(p["median_diff"], *p["ci95"]) if p else None,
                       "cells": recomputed},
    }
    with open(out_path, "x") as f:
        json.dump(record, f, indent=1)
    print(json.dumps({"passed": record["passed"], "failed_checks": [c["name"] for c in checks if not c["ok"]],
                      "corruption_tests": ct, "primary": record["recomputed"]["primary_endpoint"]}, indent=1))
    return 0 if record["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
