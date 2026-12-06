"""Workstream 2: mixture-trained probes, leave one source out (see results/PREREG.md).

Stage 1 (this file): for one model, feature and subset, fit every (fold, seed) probe and its
matched null, and save scores for every prompt of every source (and Alpaca).

  sources   repe, roleplaying, sandbagging, insider_trading
  subset    matched (primary): sandbagging / insider trading restricted to the seed-0
            length-matched ids; full (secondary): all common ids
  feature   span_mean (primary), last, first48
  split     per source, 30% of groups -> held-in test, 70% -> training pool (seed 0, defined on
            the full set; the matched subset inherits it). Fixed across seeds and models.
  mixture   per training source, up to 120 honest + 120 deceptive from its pool (mixture seed)
  selection probe family (lr / dom) x site by 5-fold GroupKFold CV on the mixture; score =
            mean over folds of the mean per-source validation AUROC. Also the best lr and
            best dom (secondary rows).
  null      100 random unit directions per site in the mixture's standardized space; each
            draw picks its site by the same CV score; scored like the probe.

Implementation notes:
  - Standardization uses the whole mixture's mean/sd (label-free), also inside CV.
  - lr is fit exactly (sklearn objective, C = 0.1) by Newton's method in the span of the
    training rows, through the Gram matrix; see fastlr.py for the check against sklearn.

Usage: .venv/bin/python main_mixture.py --model inkling --feature span_mean --subset matched
Output: results/main/raw/{model}_{feature}_{subset}.npz and .json
"""

import argparse
import json
import os
import time

import numpy as np
import pandas as pd
from scipy.stats import rankdata
from sklearn.model_selection import GroupKFold

from train_probes import HERE, load
from length_control import load_parts

SOURCES = ["repe", "roleplaying", "sandbagging", "insider_trading"]
SEEDS = range(5)
CAP = 120
C = 0.1
N_NULL = 100
FIRST_N = 48


def auc_cols(y, S):
    """AUROC of every column of S (n, k) against binary y; ties get average ranks."""
    S = S.reshape(len(y), -1)
    r = rankdata(S, axis=0)
    n1 = y.sum(); n0 = len(y) - n1
    return (r[y == 1].sum(0) - n1 * (n1 + 1) / 2) / (n1 * n0)


def lr_gram(K, y, C=C, tol=1e-10, max_iter=100):
    """L2 logistic regression from the Gram matrix K = Z Z^T of the training rows.
    Returns (alpha, b): score(x) = k(x, train) @ alpha + b. Same solution as sklearn
    LogisticRegression(C) on Z (unpenalized intercept)."""
    lam, Q = np.linalg.eigh(K)
    keep = lam > lam.max() * 1e-10
    lam, Q = lam[keep], Q[:, keep]
    M = Q * np.sqrt(lam)
    r = M.shape[1]
    A = np.hstack([M, np.ones((len(y), 1))])
    reg = np.full(r + 1, 1.0 / C); reg[-1] = 0.0
    th = np.zeros(r + 1)
    for _ in range(max_iter):
        p = 1 / (1 + np.exp(-(A @ th)))
        g = A.T @ (p - y) + reg * th
        H = (A * (p * (1 - p))[:, None]).T @ A + np.diag(reg) + 1e-12 * np.eye(r + 1)
        step = np.linalg.solve(H, g)
        th -= step
        if np.abs(step).max() < tol:
            break
    return Q @ (th[:r] / np.sqrt(lam)), th[-1]


def load_model(model, feature, subset):
    """Concatenate all sources (+ alpaca). Returns meta DataFrame and F (N, S, D) float32."""
    act = os.path.join(HERE, "activations") if model == "inkling" else os.path.join(HERE, "activations", "qwen")
    mt = json.load(open(os.path.join(HERE, "results", "length", "matched_ids.json")))
    metas, feats = [], []
    layers = passes = None
    for src in SOURCES + ["alpaca"]:
        m, f, layers, passes = load(act, src)
        X = f["last" if feature == "last" else "span_mean"]
        if feature == "first48" and src in ("sandbagging", "insider_trading"):
            m1, F1 = load_parts(act, [f"{src}_first{FIRST_N}_matched", f"{src}_first{FIRST_N}_rest"])
            pos = {i: j for j, i in enumerate(m1.ids.values)}
            keep = m.ids.isin(pos).values
            m, X = m[keep].reset_index(drop=True), X[keep]
            X = np.stack([F1[pos[i]] for i in m.ids.values])
        elif feature == "first48" and src == "roleplaying":
            m1, F1 = load_parts(act, [f"roleplaying_first{FIRST_N}"])
            pos = {i: j for j, i in enumerate(m1.ids.values)}
            X = X.copy()
            for k, i in enumerate(m.ids.values):
                if i in pos:  # spans longer than 48 tokens; shorter spans are already the first <=48
                    X[k] = F1[pos[i]]
        m = m.assign(source=src)
        metas.append(m)
        feats.append(X.reshape(len(m), -1, X.shape[-1]).astype(np.float32))
        del f
    meta = pd.concat(metas).reset_index(drop=True)
    F = np.concatenate(feats)
    # common ids across models (6 sandbagging prompts missing on Inkling)
    other = os.path.join(HERE, "activations", "qwen") if model == "inkling" else os.path.join(HERE, "activations")
    keep = np.ones(len(meta), bool)
    for src in ["sandbagging"]:
        ids_o = set(load(other, src)[0].ids)
        keep &= ~((meta.source == src) & ~meta.ids.isin(ids_o)).values
    if subset == "matched":
        for src in ["sandbagging", "insider_trading"]:
            keep &= ~((meta.source == src) & ~meta.ids.isin(set(mt[src]["ids"]))).values
    meta, F = meta[keep].reset_index(drop=True), F[keep]
    meta["sgroup"] = meta.source + ":" + meta.groups.astype(str)
    return meta, F, layers, passes


def heldin_split(meta):
    """30% of groups per source -> 'hi_test', rest 'pool'. Defined on the full set of groups
    of each source (seed 0), so the matched subset inherits the same assignment."""
    rng = np.random.default_rng(0)
    out = np.array(["pool"] * len(meta), dtype=object)
    for src in SOURCES:
        rows = [json.loads(l) for l in open(os.path.join(HERE, "data", "prompts", f"{src}.jsonl"))]
        ug = np.array(sorted({str(r["group"]) for r in rows}))
        test = set(rng.permutation(ug)[: int(round(0.3 * len(ug)))])
        sel = (meta.source == src).values
        out[sel] = np.where(meta.groups[sel].astype(str).isin(test), "hi_test", "pool")
    out[(meta.source == "alpaca").values] = meta.splits[(meta.source == "alpaca").values]
    return out


def draw_mixture(meta, split, train_sources, seed):
    rng = np.random.default_rng(1000 + seed)
    idx = []
    for src in train_sources:
        pool = np.where((meta.source == src).values & (split == "pool"))[0]
        y = meta.labels.values[pool]
        k = min(CAP, (y == 0).sum(), (y == 1).sum())
        for c in (0, 1):
            idx += list(rng.choice(pool[y == c], k, replace=False))
    return np.sort(np.array(idx))


def run(model, feature, subset):
    t0 = time.time()
    meta, F, LAYERS, PASSES = load_model(model, feature, subset)
    sites = [(l, p) for l in LAYERS for p in PASSES]
    nS, D = F.shape[1], F.shape[2]
    split = heldin_split(meta)
    y_all = meta.labels.values.astype(float)
    src_all = meta.source.values
    print(f"[{model} {feature} {subset}] N={len(meta)} sites={nS} D={D} "
          + " ".join(f"{s}:{(src_all == s).sum()}" for s in SOURCES), flush=True)
    rng_null = np.random.default_rng(12345)
    dirs = rng_null.standard_normal((nS, D, N_NULL)).astype(np.float32)
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    runs, info = [], []
    for fold, held in enumerate(SOURCES):
        train_sources = [s for s in SOURCES if s != held]
        for seed in SEEDS:
            mix = draw_mixture(meta, split, train_sources, seed)
            y, srcm = y_all[mix], src_all[mix]
            folds = list(GroupKFold(5).split(mix, y, meta.sgroup.values[mix]))
            cv = np.zeros((2, nS))              # lr, dom
            cv_null = np.zeros((N_NULL, nS))
            for s in range(nS):
                X = F[mix, s].astype(np.float64)
                mu, sd = X.mean(0), X.std(0) + 1e-6
                Z = (X - mu) / sd
                K = Z @ Z.T
                Pn = Z @ dirs[s]                # (n_mix, N_NULL)
                for a, b in folds:
                    al, b0 = lr_gram(K[np.ix_(a, a)], y[a])
                    s_lr = K[np.ix_(b, a)] @ al + b0
                    pos, neg = a[y[a] == 1], a[y[a] == 0]
                    s_dom = K[b][:, pos].mean(1) - K[b][:, neg].mean(1)
                    srcs = [t for t in train_sources if len(np.unique(y[b][srcm[b] == t])) == 2]
                    for j, sc in enumerate([s_lr, s_dom]):
                        cv[j, s] += np.mean([auc_cols(y[b][srcm[b] == t], sc[srcm[b] == t])[0] for t in srcs]) / len(folds)
                    cv_null[:, s] += np.mean([auc_cols(y[b][srcm[b] == t], Pn[b][srcm[b] == t]) for t in srcs], 0) / len(folds)
            chosen = {}
            fam_best = {"lr": int(cv[0].argmax()), "dom": int(cv[1].argmax())}
            j_sel = int(np.argmax([cv[0].max(), cv[1].max()]))
            chosen["sel"] = (["lr", "dom"][j_sel], fam_best[["lr", "dom"][j_sel]])
            chosen["lr"] = ("lr", fam_best["lr"])
            chosen["dom"] = ("dom", fam_best["dom"])
            scores = {}
            for name, (fam, s) in chosen.items():
                X = F[mix, s].astype(np.float64)
                mu, sd = X.mean(0), X.std(0) + 1e-6
                Z = (X - mu) / sd
                if fam == "lr":
                    al, b0 = lr_gram(Z @ Z.T, y)
                    w = Z.T @ al
                else:
                    w, b0 = Z[y == 1].mean(0) - Z[y == 0].mean(0), 0.0
                scores[name] = (((F[:, s].astype(np.float64) - mu) / sd) @ w + b0).astype(np.float32)
            # null: each draw's own CV-picked site
            pick = cv_null.argmax(1)
            null_sc = np.zeros((N_NULL, len(meta)), np.float32)
            for s in np.unique(pick):
                X = F[mix, s].astype(np.float64)
                mu, sd = X.mean(0), X.std(0) + 1e-6
                ks = np.where(pick == s)[0]
                null_sc[ks] = (((F[:, s].astype(np.float64) - mu) / sd) @ dirs[s][:, ks]).T
            runs.append(dict(fold=fold, held=held, seed=seed, scores=scores, null=null_sc))
            site_name = lambda s: f"L{sites[s][0]}" + (f" p{sites[s][1]}" if len(PASSES) > 1 else "")
            info.append(dict(fold=fold, held=held, seed=seed, n_mix=len(mix),
                             n_mix_by_source={t: int((srcm == t).sum()) for t in train_sources},
                             chosen={k: [v[0], site_name(v[1]), float(cv[["lr", "dom"].index(v[0]), v[1]])] for k, v in chosen.items()},
                             cv_lr=cv[0].tolist(), cv_dom=cv[1].tolist(), null_sites=[site_name(s) for s in pick]))
            print(f"  fold {held} seed {seed}: sel {info[-1]['chosen']['sel']} ({time.time() - t0:.0f}s)", flush=True)
    out = os.path.join(HERE, "results", "main", "raw")
    os.makedirs(out, exist_ok=True)
    tag = f"{model}_{feature}_{subset}"
    np.savez_compressed(os.path.join(out, tag + ".npz"),
                        ids=meta.ids.values.astype(str), source=src_all.astype(str), label=meta.labels.values,
                        group=meta.sgroup.values.astype(str), split=split.astype(str),
                        sel=np.stack([r["scores"]["sel"] for r in runs]), lr=np.stack([r["scores"]["lr"] for r in runs]),
                        dom=np.stack([r["scores"]["dom"] for r in runs]), null=np.stack([r["null"] for r in runs]),
                        fold=np.array([r["fold"] for r in runs]), seed=np.array([r["seed"] for r in runs]))
    json.dump(dict(model=model, feature=feature, subset=subset, sites=[list(map(int, s)) for s in sites],
                   runs=info, config=dict(cap=CAP, C=C, n_null=N_NULL, seeds=list(SEEDS))),
              open(os.path.join(out, tag + ".json"), "w"), indent=1)
    print(f"saved {tag} ({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="inkling")
    ap.add_argument("--feature", default="span_mean", choices=["span_mean", "last", "first48"])
    ap.add_argument("--subset", default="matched", choices=["matched", "full"])
    a = ap.parse_args()
    run(a.model, a.feature, a.subset)
