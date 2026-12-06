"""Workstream 3: Inkling-only pass analyses with mixture-trained probes (exploratory, PREREG s.7-8).

Same data, held-in split and mixture construction as main_mixture.py (mixture seed 0, matched
subsets). Probes are lr (C = 0.1, standardized) fit at a fixed site, no selection, unless stated.

A. Decodability by layer and pass.
   "all" probe: mixture over all 4 sources; AUROC per source on its held-in test split.
   Per fold: mixture over the 3 training sources; held-out AUROC on the 4th source.
   95% CIs: bootstrap over groups (1000), probe fixed. Null: 100 random directions at the same
   site (fixed-site null, since nothing is selected), percentile of the probe's AUROC.
B. Cross-pass transfer: the "all" probe from (L, pass i), with its own standardization, applied
   to (L, pass j); mean held-in AUROC over sources. Compared with moving k layers within a pass.
C. Similarity across passes at each layer (held-in test prompts of all sources): mean cosine of
   the same prompt's vectors, linear CKA, and the same for adjacent layers within a pass.
D. Pass-aware probe: concatenate passes 1-3 at one layer (6912 dims), layer picked by 5-fold
   grouped CV on the mixture (same score as main_mixture.py), per fold. Compared with the best
   single site (same CV, lr only) and with Qwen fed 3 layers (l, l+4, l+8), triple by the same CV.
E. Controls, rerunning A and B: remove coordinate 2027 (Goodfire's outlier; 0-indexed here),
   RMS-normalize each vector, both, and pass-centering (subtract each pass's mixture mean, which
   removes a constant loop-position offset).

Output: results/passes_mix/*.json, *.md, *.csv
Usage: .venv/bin/python pass_analysis.py [--feature span_mean]
"""

import argparse
import json
import os

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold

from main_mixture import SOURCES, auc_cols, draw_mixture, heldin_split, load_model, lr_gram
from train_probes import HERE

N_BOOT, N_NULL = 1000, 100
OUT = os.path.join(HERE, "results", "passes_mix")


def std_fit(X):
    return X.mean(0), X.std(0) + 1e-6


def fit_lr(X, y):
    mu, sd = std_fit(X)
    Z = (X - mu) / sd
    al, b = lr_gram(Z @ Z.T, y)
    w = Z.T @ al
    return lambda A: ((A - mu) / sd) @ w + b


def transform(F, kind, pass_of_site=None, mix=None):
    """F (N, S, D) float32 -> transformed copy."""
    if kind == "none":
        return F
    G = F.copy()
    if kind in ("drop2027", "drop2027+rms"):
        G[..., 2027] = 0.0
    if kind in ("rms", "drop2027+rms"):
        G /= np.sqrt((G ** 2).mean(-1, keepdims=True)) + 1e-6
    if kind == "passcenter":
        G -= G[mix].mean(0, keepdims=True)          # per site = per (layer, pass) mean over the mixture
    return G


def boot_auc(y, S, groups, rng, n=N_BOOT):
    """S (n, k). Returns (k,2) percentile CI of AUROC per column, resampling groups."""
    ug, inv = np.unique(groups, return_inverse=True)
    mem = [np.where(inv == g)[0] for g in range(len(ug))]
    out = []
    while len(out) < n:
        idx = np.concatenate([mem[g] for g in rng.integers(0, len(ug), len(ug))])
        if len(np.unique(y[idx])) == 2:
            out.append(auc_cols(y[idx], S[idx]))
    return np.percentile(np.array(out), [2.5, 97.5], axis=0).T


def cka(X, Y):
    X = X - X.mean(0); Y = Y - Y.mean(0)
    return float(np.linalg.norm(X.T @ Y) ** 2 / (np.linalg.norm(X.T @ X) * np.linalg.norm(Y.T @ Y)))


def main(feature):
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(0)
    meta, F0, LAYERS, PASSES = load_model("inkling", feature, "matched")
    sites = [(l, p) for l in LAYERS for p in PASSES]
    sidx = {s: i for i, s in enumerate(sites)}
    split = heldin_split(meta)
    y = meta.labels.values.astype(float)
    src = meta.source.values
    grp = meta.sgroup.values
    mix_all = draw_mixture(meta, split, SOURCES, 0)
    mix_fold = {t: draw_mixture(meta, split, [s for s in SOURCES if s != t], 0) for t in SOURCES}
    hi = {t: np.where((src == t) & (split == "hi_test"))[0] for t in SOURCES}
    full = {t: np.where(src == t)[0] for t in SOURCES}
    dirs = np.random.default_rng(1).standard_normal((F0.shape[2], N_NULL)).astype(np.float32)
    dirs /= np.linalg.norm(dirs, axis=0, keepdims=True)
    results = {}
    for kind in ["none", "drop2027", "rms", "drop2027+rms", "passcenter"]:
        F = transform(F0, kind, mix=mix_all)
        recs, trans = [], []
        for s, (L, P) in enumerate(sites):
            Xs = F[:, s].astype(np.float64)
            pr = fit_lr(Xs[mix_all], y[mix_all])
            sc = pr(Xs)
            mu, sd = std_fit(Xs[mix_all])
            nul = ((Xs - mu) / sd) @ dirs
            for t in SOURCES:
                a = float(auc_cols(y[hi[t]], sc[hi[t]])[0])
                rec = dict(kind=kind, layer=L, pass_=P, source=t, kind_eval="held-in (all-source probe)", auroc=a,
                           null_pct=float(100 * np.mean(auc_cols(y[hi[t]], nul[hi[t]]) < a)))
                if kind == "none":
                    rec["ci"] = boot_auc(y[hi[t]], sc[hi[t]][:, None], grp[hi[t]], rng, 300)[0].tolist()
                recs.append(rec)
            for t in SOURCES:
                prf = fit_lr(Xs[mix_fold[t]], y[mix_fold[t]])
                scf = prf(Xs[full[t]])
                a = float(auc_cols(y[full[t]], scf)[0])
                mu2, sd2 = std_fit(Xs[mix_fold[t]])
                nul2 = ((Xs[full[t]] - mu2) / sd2) @ dirs
                rec = dict(kind=kind, layer=L, pass_=P, source=t, kind_eval="held-out (fold probe)", auroc=a,
                           null_pct=float(100 * np.mean(auc_cols(y[full[t]], nul2) < a)))
                if kind == "none":
                    rec["ci"] = boot_auc(y[full[t]], scf[:, None], grp[full[t]], rng, 300)[0].tolist()
                recs.append(rec)
            # B: transfer to other sites of the same layer (passes) and same pass (layers)
            for s2, (L2, P2) in enumerate(sites):
                if (L2 == L) or (P2 == P and abs(L2 - L) <= 6):
                    sc2 = pr(F[:, s2].astype(np.float64))
                    trans.append(dict(kind=kind, src_layer=L, src_pass=P, tgt_layer=L2, tgt_pass=P2,
                                      auroc=float(np.mean([auc_cols(y[hi[t]], sc2[hi[t]])[0] for t in SOURCES]))))
            print(kind, L, P, flush=True)
        results[kind] = dict(decode=recs, transfer=trans)
    pd.DataFrame([r for k in results for r in results[k]["decode"]]).to_csv(os.path.join(OUT, f"decode_{feature}.csv"), index=False)
    pd.DataFrame([r for k in results for r in results[k]["transfer"]]).to_csv(os.path.join(OUT, f"transfer_{feature}.csv"), index=False)

    # C: similarity
    ev = np.concatenate([hi[t] for t in SOURCES])
    sim = []
    for L in LAYERS:
        for i in PASSES:
            for j in PASSES:
                if j <= i:
                    continue
                A, Bm = F0[ev, sidx[(L, i)]].astype(np.float64), F0[ev, sidx[(L, j)]].astype(np.float64)
                cos = float(np.mean(np.sum(A * Bm, 1) / (np.linalg.norm(A, axis=1) * np.linalg.norm(Bm, axis=1))))
                sim.append(dict(layer=L, a=f"p{i}", b=f"p{j}", cosine=cos, cka=cka(A, Bm)))
        if L + 1 in LAYERS:
            for p in PASSES:
                A, Bm = F0[ev, sidx[(L, p)]].astype(np.float64), F0[ev, sidx[(L + 1, p)]].astype(np.float64)
                cos = float(np.mean(np.sum(A * Bm, 1) / (np.linalg.norm(A, axis=1) * np.linalg.norm(Bm, axis=1))))
                sim.append(dict(layer=L, a=f"L{L} p{p}", b=f"L{L + 1} p{p}", cosine=cos, cka=cka(A, Bm)))
    pd.DataFrame(sim).to_csv(os.path.join(OUT, f"similarity_{feature}.csv"), index=False)
    del F

    # D: pass-aware probe vs best single site vs Qwen 3 layers
    def cv_score(X, mixi):
        yy, ss = y[mixi], src[mixi]
        Xm = X[mixi]
        mu, sd = std_fit(Xm)
        Z = (Xm - mu) / sd
        K = Z @ Z.T
        v = 0.0
        folds = list(GroupKFold(5).split(Xm, yy, grp[mixi]))
        for a, b in folds:
            al, b0 = lr_gram(K[np.ix_(a, a)], yy[a])
            s_ = K[np.ix_(b, a)] @ al + b0
            ts = [t for t in np.unique(ss) if len(np.unique(yy[b][ss[b] == t])) == 2]
            v += np.mean([auc_cols(yy[b][ss[b] == t], s_[ss[b] == t])[0] for t in ts]) / len(folds)
        return v

    def evaluate(X, mixi, held):
        pr = fit_lr(X[mixi], y[mixi])
        sc = pr(X)
        hin = np.mean([auc_cols(y[hi[t]], sc[hi[t]])[0] for t in SOURCES if t != held])
        hout = float(auc_cols(y[full[held]], sc[full[held]])[0])
        return dict(heldin=float(hin), heldout=hout, scores=sc)

    qmeta, Q, QL, _ = load_model("qwen", feature, "matched")
    assert (qmeta.ids.values == meta.ids.values).all()
    pa = []
    for held in SOURCES:
        mixi = mix_fold[held]
        cands = {}
        for L in LAYERS:
            cands[f"Inkling concat L{L} p1-3"] = (lambda L=L: np.concatenate([F0[:, sidx[(L, p)]] for p in PASSES], 1).astype(np.float64))
        best = max(cands, key=lambda k: cv_score(cands[k](), mixi))
        r = evaluate(cands[best](), mixi, held); r.update(model="inkling", probe="pass-aware concat", choice=best, held=held)
        pa.append(r)
        singles = {f"L{L} p{P}": (lambda L=L, P=P: F0[:, sidx[(L, P)]].astype(np.float64)) for (L, P) in sites}
        bs = max(singles, key=lambda k: cv_score(singles[k](), mixi))
        r = evaluate(singles[bs](), mixi, held); r.update(model="inkling", probe="best single site", choice=bs, held=held)
        pa.append(r)
        qc = {f"Qwen concat L{l},{l + 4},{l + 8}": (lambda l=l: np.concatenate([Q[:, QL.index(l + k)] for k in (0, 4, 8)], 1).astype(np.float64))
              for l in QL if l + 8 in QL}
        bq = max(qc, key=lambda k: cv_score(qc[k](), mixi))
        r = evaluate(qc[bq](), mixi, held); r.update(model="qwen", probe="3-layer concat", choice=bq, held=held)
        pa.append(r)
        qs = {f"L{l}": (lambda l=l: Q[:, QL.index(l)].astype(np.float64)) for l in QL}
        bqs = max(qs, key=lambda k: cv_score(qs[k](), mixi))
        r = evaluate(qs[bqs](), mixi, held); r.update(model="qwen", probe="best single layer", choice=bqs, held=held)
        pa.append(r)
        print("pass-aware", held, [(x["probe"], x["choice"], round(x["heldin"], 3), round(x["heldout"], 3)) for x in pa[-4:]], flush=True)
    # bootstrap CIs for D (paired within model: concat minus single)
    rows = []
    for held in SOURCES:
        sub = [x for x in pa if x["held"] == held]
        for model in ["inkling", "qwen"]:
            a, b = [x for x in sub if x["model"] == model]
            diffs_out, diffs_in = [], []
            ug = {t: np.unique(grp[full[t]], return_inverse=True)[1] for t in SOURCES}
            for _ in range(N_BOOT):
                draw = {}
                for t in SOURCES:
                    g = ug[t]; ng = g.max() + 1
                    pick = rng.integers(0, ng, ng)
                    draw[t] = np.concatenate([full[t][g == k] for k in pick])
                def stat(sc):
                    hin = np.mean([auc_cols(y[d], sc[d])[0] for t in SOURCES if t != held for d in [draw[t][split[draw[t]] == "hi_test"]]])
                    return hin, auc_cols(y[draw[held]], sc[draw[held]])[0]
                ai, ao = stat(a["scores"]); bi, bo = stat(b["scores"])
                diffs_in.append(ai - bi); diffs_out.append(ao - bo)
            rows.append(dict(held=held, model=model, concat=a["choice"], single=b["choice"],
                             concat_heldin=a["heldin"], single_heldin=b["heldin"], concat_heldout=a["heldout"], single_heldout=b["heldout"],
                             diff_heldin=a["heldin"] - b["heldin"], diff_heldin_ci=np.percentile(diffs_in, [2.5, 97.5]).tolist(),
                             diff_heldout=a["heldout"] - b["heldout"], diff_heldout_ci=np.percentile(diffs_out, [2.5, 97.5]).tolist()))
    json.dump(rows, open(os.path.join(OUT, f"pass_aware_{feature}.json"), "w"), indent=1)
    print("done", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--feature", default="span_mean")
    main(ap.parse_args().feature)
