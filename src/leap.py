"""Algorithm 1 of arXiv 2506.05500v1 (single-leap Hermite U-statistic) and the naive M_n = Phi Phi^T, for Gaussian parity.

Labels are binary, so the kernel is K(y, y') = y y' and U_n = (n^2 Phi Phi^T - sum_i phi_i phi_i^T) / (n (n - 1)).
"""
import numpy as np


def sample_parity(n, d, r, rng):
    """X ~ N(0, I_d), y = sign(prod of the first r coordinates of W^T X), W a random d x r orthonormal frame."""
    w, _ = np.linalg.qr(rng.standard_normal((d, r)))
    x = rng.standard_normal((n, d))
    y = np.sign(np.prod(x @ w, axis=1))
    y[y == 0] = 1.0
    return x, y, w


def phi_k3(x):
    """Unfolded normalized Hermite tensor h_3, shape (n, d, d^2)."""
    n, d = x.shape
    eye = np.eye(d)
    t = np.einsum("na,nb,nc->nabc", x, x, x)
    t -= np.einsum("na,bc->nabc", x, eye)
    t -= np.einsum("nb,ac->nabc", x, eye)
    t -= np.einsum("nc,ab->nabc", x, eye)
    return t.reshape(n, d, d * d) / np.sqrt(6.0)


def mean_phi_and_diag(x, y, k):
    """Return Phi = (1/n) sum y_i phi_i and D = sum_i phi_i phi_i^T."""
    n, d = x.shape
    if k == 2:
        phi_bar = (np.einsum("n,na,nb->ab", y, x, x) / n - np.eye(d) * y.mean()) / np.sqrt(2.0)
        sq = np.einsum("na,na->n", x, x)
        diag = 0.5 * (np.einsum("n,na,nb->ab", sq - 2.0, x, x) + n * np.eye(d))
        return phi_bar, diag
    if k == 3:
        phi_bar = np.zeros((d, d * d))
        diag = np.zeros((d, d))
        for start in range(0, n, 256):
            p = phi_k3(x[start:start + 256])
            phi_bar += np.einsum("n,nij->ij", y[start:start + 256], p)
            diag += np.einsum("nij,nkj->ik", p, p)
        return phi_bar / n, diag
    raise ValueError("k must be 2 or 3")


def estimators(x, y, k):
    n = x.shape[0]
    phi_bar, diag = mean_phi_and_diag(x, y, k)
    naive = phi_bar @ phi_bar.T
    ustat = (n * n * naive - diag) / (n * (n - 1))
    return {"naive": naive, "ustat": ustat, "diag_over_n2": diag / (n * n)}


def top_subspace(m, s):
    vals, vecs = np.linalg.eigh((m + m.T) / 2)
    return vecs[:, np.argsort(vals)[::-1][:s]]


def subspace_error(u_hat, w):
    """||Pi_hat - Pi_star||_op, in [0, 1]."""
    p_hat = u_hat @ u_hat.T
    p_star = w @ w.T
    return float(np.abs(np.linalg.eigvalsh(p_hat - p_star)).max())


def run_trial(d, k, n, seed):
    rng = np.random.default_rng(seed)
    x, y, w = sample_parity(n, d, k, rng)
    est = estimators(x, y, k)
    out = {"d": d, "k": k, "n": n, "seed": seed}
    for name in ("naive", "ustat"):
        out[f"err_{name}"] = subspace_error(top_subspace(est[name], k), w)
    return out
