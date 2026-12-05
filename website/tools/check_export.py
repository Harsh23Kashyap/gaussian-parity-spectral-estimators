"""Check an exported seed record against the saved trials, the site data hash and claims.json. Exit 1 on any mismatch."""
import hashlib
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TRIALS = os.path.join(PKG, "results", "extension", "trials.jsonl")
FIELDS = ("d", "ratio", "n", "seed", "err_naive", "err_ustat", "aniso_perp")


def main(path):
    rec = json.load(open(path))
    problems = []
    for key in ("schema", "package_version", "data_sha256", "claim_ids", "exported_at", "setting", "selected", "compare", "trials_sha256"):
        if key not in rec:
            problems.append(f"missing {key}")
    if problems:
        return problems
    site = os.path.join(PKG, "website", "dist", "data.json")
    if not os.path.exists(site):
        site = os.path.join(PKG, "website", "public", "data.json")
    data = json.load(open(site))
    if rec["data_sha256"] != data["data_sha256"]:
        problems.append("data_sha256 does not match the site data")
    if rec["package_version"] != data["package_version"]:
        problems.append("package_version does not match the site data")
    if rec["trials_sha256"] != hashlib.sha256(open(TRIALS, "rb").read()).hexdigest():
        problems.append("trials_sha256 does not match results/extension/trials.jsonl")
    claim_ids = {c["id"] for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    if not rec["claim_ids"] or not set(rec["claim_ids"]) <= claim_ids:
        problems.append(f"claim ids {rec['claim_ids']} not all in claims.json")
    trials = {(f"d{t['d']}_r{t['ratio']}", t["seed"]): t for t in map(json.loads, filter(str.strip, open(TRIALS)))}
    for role in ("selected", "compare"):
        got = rec[role]
        src = trials.get((rec["setting"], got.get("seed")))
        if src is None:
            problems.append(f"{role} seed {got.get('seed')} not in setting {rec['setting']}")
            continue
        for f in FIELDS:
            if got.get(f) != src[f]:
                problems.append(f"{role} field {f} differs from trials.jsonl")
    if rec.get("cell") != data["cells"].get(rec["setting"]):
        problems.append("cell summary differs from the site data")
    return problems


if __name__ == "__main__":
    found = main(sys.argv[1])
    for p in found:
        print("FAIL", p)
    print("export check", "FAIL" if found else "PASS")
    sys.exit(1 if found else 0)
