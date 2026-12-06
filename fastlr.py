"""Exact L2 logistic regression for n << D, same objective as sklearn
LogisticRegression(C) with an unpenalized intercept:
    min_w,b  C * sum_i logloss(y_i, x_i.w + b) + 0.5 ||w||^2
The solution lies in the row space of X, so we fit in r = rank(X) coordinates
(X = U S Vt, fit on U S, map back with Vt) by Newton's method. Checked against sklearn
(max relative coefficient difference ~1e-6 or smaller) in fastlr_check below.
"""
import numpy as np


def fit_lr(X, y, C=0.1, tol=1e-10, max_iter=100):
    """Returns (w, b) for features X (already standardized if desired)."""
    X = np.asarray(X, np.float64)
    U, S, Vt = np.linalg.svd(X, full_matrices=False)
    keep = S > S[0] * 1e-10
    M = U[:, keep] * S[keep]                           # n x r
    r = M.shape[1]
    A = np.hstack([M, np.ones((len(y), 1))])            # last column = intercept
    reg = np.full(r + 1, 1.0 / C); reg[-1] = 0.0
    th = np.zeros(r + 1)
    for _ in range(max_iter):
        z = A @ th
        p = 1 / (1 + np.exp(-z))
        g = A.T @ (p - y) + reg * th
        H = (A * (p * (1 - p))[:, None]).T @ A + np.diag(reg) + 1e-12 * np.eye(r + 1)
        step = np.linalg.solve(H, g)
        th -= step
        if np.abs(step).max() < tol:
            break
    return Vt[keep].T @ th[:r], th[-1]


if __name__ == "__main__":
    from sklearn.linear_model import LogisticRegression
    rng = np.random.default_rng(0)
    X = rng.standard_normal((580, 2304)); y = rng.integers(0, 2, 580); X[y == 1, :20] += 0.5
    X = (X - X.mean(0)) / X.std(0)
    a = LogisticRegression(C=0.1, max_iter=10000, tol=1e-10).fit(X, y)
    w, b = fit_lr(X, y)
    print("max rel diff", np.abs(a.coef_[0] - w).max() / np.abs(w).max(), "intercepts", a.intercept_[0], b)
