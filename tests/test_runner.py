import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import analyze  # noqa: E402
import run_extension  # noqa: E402


def make_pkg(tmp_path, sealed_text="a"):
    (tmp_path / "results").mkdir()
    (tmp_path / "PROTOCOL.md").write_text(sealed_text)
    from prt import integrity
    integrity.seal(str(tmp_path), ["PROTOCOL.md"])
    return tmp_path


def test_refuses_broken_seal(tmp_path):
    pkg = make_pkg(tmp_path)
    (pkg / "PROTOCOL.md").write_text("edited")
    with pytest.raises(SystemExit, match="seal broken"):
        run_extension.main(pkg)


def test_refuses_existing_results(tmp_path):
    pkg = make_pkg(tmp_path)
    (pkg / "results" / "extension").mkdir()
    (pkg / "results" / "extension" / "trials.jsonl").write_text("{}\n")
    with pytest.raises(SystemExit, match="refusing to overwrite"):
        run_extension.main(pkg)


def test_trial_fields():
    rec = run_extension.trial(6, 2, 1)
    assert set(rec) >= {"err_naive", "err_ustat", "aniso_perp", "n"}
    assert rec["n"] == round(2 * 6 ** 1.5)


def test_analysis_verdicts():
    rows = [{"d": 30, "ratio": 8, "n": 1315, "seed": s, "err_naive": 0.8, "err_ustat": 0.5 + 0.001 * s, "aniso_perp": s}
            for s in range(30)]
    assert analyze.analyze(rows)["primary_verdict"] == "supported"
    tie = [dict(r, err_naive=r["err_ustat"] + (0.001 if r["seed"] % 2 else -0.001)) for r in rows]
    assert analyze.analyze(tie)["primary_verdict"] == "tie"
    assert json.dumps(analyze.analyze(rows))
