"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TRIALS = "results/extension/trials.jsonl"
CELL_FIELDS = ("n", "n_seeds", "median_diff", "ci95", "median_err_naive", "median_err_ustat")
TRIAL_FIELDS = ("d", "ratio", "n", "seed", "err_naive", "err_ustat", "aniso_perp")
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    analysis = json.load(open(os.path.join(PKG, "results", "extension", "analysis.json")))
    data["primary_verdict"] = analysis["primary_verdict"]
    data["cells"] = {}
    for key, cell in analysis["cells"].items():
        data["cells"][key] = {f: cell[f] for f in CELL_FIELDS}
    trials = [json.loads(line) for line in open(os.path.join(PKG, TRIALS)) if line.strip()]
    data["trials"] = [{f: t[f] for f in TRIAL_FIELDS} for t in trials]
    data["trials_sha256"] = sha256(os.path.join(PKG, TRIALS))
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
