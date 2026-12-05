import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import leap  # noqa: E402


def brute_phi(x, k):
    d = x.shape[0]
    if k == 2:
        return (np.outer(x, x) - np.eye(d)) / np.sqrt(2.0)
    t = np.zeros((d, d, d))
    for a in range(d):
        for b in range(d):
            for c in range(d):
                t[a, b, c] = x[a] * x[b] * x[c] - x[a] * (b == c) - x[b] * (a == c) - x[c] * (a == b)
    return t.reshape(d, d * d) / np.sqrt(6.0)


def test_closed_forms_match_brute_force():
    rng = np.random.default_rng(0)
    for k, d in ((2, 5), (3, 4)):
        x = rng.standard_normal((7, d))
        y = np.sign(rng.standard_normal(7))
        phis = [brute_phi(xi, k) for xi in x]
        phi_bar, diag = leap.mean_phi_and_diag(x, y, k)
        assert np.allclose(phi_bar, sum(yi * p for yi, p in zip(y, phis)) / 7)
        assert np.allclose(diag, sum(p @ p.T for p in phis))
        n = 7
        pairs = sum(y[i] * y[j] * phis[i] @ phis[j].T for i in range(n) for j in range(n) if i != j)
        assert np.allclose(leap.estimators(x, y, k)["ustat"], pairs / (n * (n - 1)))


def test_hermite_k3_unbiased_moment():
    rng = np.random.default_rng(1)
    p = leap.phi_k3(rng.standard_normal((40000, 3)))
    assert np.abs(p.mean(axis=0)).max() < 0.05


def test_subspace_error_bounds():
    w = np.linalg.qr(np.random.default_rng(2).standard_normal((6, 2)))[0]
    assert leap.subspace_error(w, w) < 1e-10
    other = np.linalg.qr(np.eye(6)[:, 4:] - w @ (w.T @ np.eye(6)[:, 4:]))[0]
    assert abs(leap.subspace_error(other, w) - 1.0) < 1e-8


def test_large_n_recovers_2_parity():
    out = leap.run_trial(d=10, k=2, n=20000, seed=3)
    assert out["err_ustat"] < 0.2 and out["err_naive"] < 0.2
