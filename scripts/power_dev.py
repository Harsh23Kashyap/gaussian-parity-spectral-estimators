"""Development-slice discriminating-power check for 3-parity (seeds 2000 to 2005). Writes results/power-dev.jsonl once."""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import leap  # noqa: E402

with open(ROOT / "results" / "power-dev.jsonl", "x") as out:
    for d in (10, 20, 30):
        for ratio in (1, 2, 4, 8):
            for seed in range(2000, 2006):
                t0 = time.time()
                rec = leap.run_trial(d=d, k=3, n=int(round(ratio * d ** 1.5)), seed=seed)
                rec["ratio"] = ratio
                rec["seconds"] = round(time.time() - t0, 4)
                out.write(json.dumps(rec) + "\n")
