"""Clean rerun of the sealed extension and analysis into results/rerun-1/ (PROTOCOL.md "Rerun tolerance").

Calls the sealed runner and analysis unchanged, only redirecting the output directory. Run with python -B -E -s
and PYTHONDONTWRITEBYTECODE=1 so no bytecode cache is read or written.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
import run_extension  # noqa: E402
import analyze  # noqa: E402

OUT = "results/rerun-1/extension"

if __name__ == "__main__":
    run_extension.OUT = OUT
    run_extension.main(ROOT)
    rows = [json.loads(line) for line in open(ROOT / OUT / "trials.jsonl")]
    with open(ROOT / OUT / "analysis.json", "x") as f:
        json.dump(analyze.analyze(rows), f, indent=1)
    print(OUT)
