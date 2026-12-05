"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    analysis = json.load(open(os.path.join(PKG, "results", "extension", "analysis.json")))
    if data.get("primary_verdict") != analysis["primary_verdict"]:
        problems.append("primary_verdict differs from analysis.json")
    if set(data.get("cells", {})) != set(analysis["cells"]):
        problems.append("cell keys differ from analysis.json")
    for key, cell in data.get("cells", {}).items():
        for f, v in cell.items():
            if analysis["cells"].get(key, {}).get(f) != v:
                problems.append(f"cell {key} field {f} differs from analysis.json")
    trials_path = os.path.join(PKG, "results", "extension", "trials.jsonl")
    trials = [json.loads(line) for line in open(trials_path) if line.strip()]
    if len(trials) != len(data.get("trials", [])):
        problems.append(f"trial count {len(data.get('trials', []))} != {len(trials)}")
    for i, (src, got) in enumerate(zip(trials, data.get("trials", []))):
        for f, v in got.items():
            if src.get(f) != v:
                problems.append(f"trial {i} field {f} differs from trials.jsonl")
    if data.get("trials_sha256") != hashlib.sha256(open(trials_path, "rb").read()).hexdigest():
        problems.append("trials_sha256 does not match trials.jsonl")
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data.get("data_sha256"):
        problems.append("data_sha256 does not match the data body")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
