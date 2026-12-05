"""Compare results/rerun-1/extension with results/extension by the PROTOCOL.md rerun tolerance (1e-8). Imports no project code."""
import json, sys
from pathlib import Path
R = Path(".")
a = [json.loads(l) for l in open(R/"results/extension/trials.jsonl")]
b = [json.loads(l) for l in open(R/"results/rerun-1/extension/trials.jsonl")]
diffs = []
if len(a) != len(b): diffs.append(f"row count {len(a)} vs {len(b)}")
maxdev = 0.0
for i, (x, y) in enumerate(zip(a, b)):
    for k in ("d", "k", "ratio", "n", "seed"):
        if x[k] != y[k]: diffs.append(f"row {i} {k}: {x[k]} vs {y[k]}")
    for k in ("err_naive", "err_ustat", "aniso_perp"):
        dv = abs(x[k] - y[k]); maxdev = max(maxdev, dv)
        if dv > 1e-8: diffs.append(f"row {i} {k}: {x[k]} vs {y[k]}")
A = json.load(open(R/"results/extension/analysis.json")); B = json.load(open(R/"results/rerun-1/extension/analysis.json"))
amax = 0.0
for c, v in A["cells"].items():
    for k, val in v.items():
        w = B["cells"][c][k]
        vals = zip(val, w) if isinstance(val, list) else [(val, w)]
        for p, q in vals:
            amax = max(amax, abs(p - q))
            if abs(p - q) > 1e-8: diffs.append(f"{c}.{k}: {p} vs {q}")
if A["primary_verdict"] != B["primary_verdict"]: diffs.append("primary_verdict differs")
if A["nonfinite_trials_excluded"] != B["nonfinite_trials_excluded"]: diffs.append("nonfinite count differs")
print(json.dumps({"diffs": diffs, "max_trial_dev": maxdev, "max_analysis_dev": amax, "verdict": B["primary_verdict"], "primary": B["cells"]["d30_r8"]["median_diff"]}))
