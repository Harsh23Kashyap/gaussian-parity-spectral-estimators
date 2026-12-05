"""Development-slice baseline for 2-parity. Writes results/baseline-dev.jsonl once."""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import leap  # noqa: E402

out_path = ROOT / "results" / "baseline-dev.jsonl"
with open(out_path, "x") as out:
    for d in (20, 40):
        for ratio in (2, 8, 32):
            for seed in range(1000, 1006):
                t0 = time.time()
                rec = leap.run_trial(d=d, k=2, n=ratio * d, seed=seed)
                rec["ratio"] = ratio
                rec["seconds"] = round(time.time() - t0, 4)
                out.write(json.dumps(rec) + "\n")
print("wrote", out_path)
