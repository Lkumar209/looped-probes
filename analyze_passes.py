"""Per-pass transfer on Inkling, and the Q3 cross-pass vs cross-layer matrices.

Part A, per-pass transfer (Inkling): for each pass p, use only the 12 sites
(layers 6-17, pass p). Probes trained on RepE (lr, dom), layer picked on
roleplaying dev, reported on roleplaying test, with a matched null of 100
random directions over the same 12 sites (same selection). Also an
in-domain lr per pass (trained on roleplaying dev, layer by 5-fold CV).

Part B, cross-site transfer (Q3). Probe = lr trained on roleplaying dev at a
source site, scored on roleplaying test at a target site, keeping the
source site's standardization (a fixed probe). AUROC ignores any constant
shift or scale in the score, so this measures whether the direction carries
over, not whether a threshold does.
  Inkling cross-pass: same layer, pass i -> pass j (3x3 per layer, 12 layers)
  Inkling cross-layer: same pass, layer L -> L+k
  Qwen cross-layer:    layer L -> L+k (its only option)
In Inkling, moving one pass at the same layer is 12 layers of computation
(one trip round the loop), so the closest Qwen comparison is k = 12.
Drops are AUROC(source=target) minus AUROC(source->target), averaged over
pairs; 95% CIs bootstrap roleplaying scenarios (1000 resamples).

Output: results/passes.json, results/passes.md
"""

import json
import os

import numpy as np
from scipy.stats import rankdata
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import GroupKFold

from train_probes import HERE, Std, fit, load, auc, boot_ci, pct

N_NULL, N_BOOT = 100, 1000
FEATURES = ["span_mean", "last"]
rng = np.random.default_rng(0)


def fast_auc(y, s):
    """AUROC via ranks (no ties expected in float scores)."""
    order = np.argsort(s)
    r = np.empty(len(s))
    r[order] = np.arange(1, len(s) + 1)
    n1 = y.sum()
    n0 = len(y) - n1
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n0 * n1)


def auc_rows(y, S):
    """AUROC of each row of S (M, n) against y, average ranks so bootstrap duplicates tie."""
    r = rankdata(S, axis=1)
    n1 = y.sum()
    n0 = len(y) - n1
    return (r[:, y == 1].sum(1) - n1 * (n1 + 1) / 2) / (n0 * n1)


def boot_indices(g, dev, test, rng_b):
    """Shared scenario resamples (dev and test resampled separately), same for every pass and feature."""
    out = []
    by = {u: np.where(g == u)[0] for u in np.unique(g)}
    ud, ut = np.unique(g[dev]), np.unique(g[test])
    for _ in range(N_BOOT):
        d = np.concatenate([by[u] for u in rng_b.choice(ud, len(ud))])
        t = np.concatenate([by[u] for u in rng_b.choice(ut, len(ut))])
        out.append((d, t, rng_b.integers(0, N_NULL, N_NULL)))
    return out


def boot_pass(real, null, y, boots):
    """real (2, L, N) lr/dom scores, null (K, L, N). Per resample: redo the dev-based layer pick for the
    probes and for every null draw (null draws also resampled), then score on resampled test.
    Returns test AUROC of the picked probe (2, B) and its null percentile (2, B)."""
    K, L, N = null.shape
    allS = np.concatenate([real, null]).reshape(-1, N)
    A, P = [], []
    for d, t, kk in boots:
        if len(np.unique(y[d])) < 2 or len(np.unique(y[t])) < 2:
            continue
        ad = auc_rows(y[d], allS[:, d]).reshape(-1, L)
        at = auc_rows(y[t], allS[:, t]).reshape(-1, L)
        sel = at[np.arange(len(at)), ad.argmax(1)]
        rs, ns = sel[:2], sel[2:][kk]
        A.append(rs)
        P.append([100 * np.mean(ns < x) for x in rs])
    return np.array(A).T, np.array(P).T


def part_a(boot=False):
    act = os.path.join(HERE, "activations")
    repe_m, repe_f, LAYERS, PASSES = load(act, "repe")
    rp_m, rp_f, _, _ = load(act, "roleplaying")
    tr = (repe_m.splits == "train").values
    dev, test = (rp_m.splits == "dev").values, (rp_m.splits == "test").values
    y_tr, y_rp, g_rp = repe_m.labels.values[tr], rp_m.labels.values, rp_m.groups.values
    out = []
    boots = boot_indices(g_rp, dev, test, np.random.default_rng(1)) if boot else None
    store = {}
    for feat in FEATURES:
        D = rp_f[feat].shape[-1]
        for pi, P in enumerate(PASSES):
            sites = list(range(len(LAYERS)))
            res = dict(feature=feat, pass_=P)
            # RepE-trained probes
            allsc = {}
            for m in ["lr", "dom"]:
                devs, scorers = [], []
                for li in sites:
                    s = fit(repe_f[feat][tr, li, pi], y_tr, m)
                    sc = s(rp_f[feat][:, li, pi])
                    devs.append(auc(y_rp[dev], sc[dev]))
                    scorers.append(sc)
                j = int(np.argmax(devs))
                allsc[m] = np.array(scorers)
                sc = scorers[j]
                res[f"repe_{m}"] = dict(layer=LAYERS[j], test_auroc=auc(y_rp[test], sc[test]),
                                        test_auroc_ci=boot_ci(g_rp[test], y_rp[test], sc[test], auc, rng))
            # matched null over this pass's 12 sites
            dirs = rng.standard_normal((N_NULL, len(sites), D))
            dirs /= np.linalg.norm(dirs, axis=-1, keepdims=True)
            Z = [Std(repe_f[feat][tr, li, pi])(rp_f[feat][:, li, pi]) for li in sites]
            nd = np.array([[fast_auc(y_rp[dev], (Z[li] @ dirs[k, li])[dev]) for li in sites] for k in range(N_NULL)])
            nt = np.array([[fast_auc(y_rp[test], (Z[li] @ dirs[k, li])[test]) for li in sites] for k in range(N_NULL)])
            null = nt[np.arange(N_NULL), nd.argmax(1)]
            for m in ["lr", "dom"]:
                res[f"repe_{m}"]["null_pct"] = pct(null, res[f"repe_{m}"]["test_auroc"])
            res["null_95"] = float(np.percentile(null, 95))
            if boot:
                real = np.stack([allsc["lr"], allsc["dom"]])
                nullS = np.stack([np.stack([Z[li] @ dirs[k, li] for li in sites]) for k in range(N_NULL)])
                A, Pc = boot_pass(real, nullS, y_rp, boots)
                store[(feat, P)] = (A, Pc)
                for i, m in enumerate(["lr", "dom"]):
                    res[f"repe_{m}"]["null_pct_ci"] = [float(np.percentile(Pc[i], 2.5)), float(np.percentile(Pc[i], 97.5))]
                    res[f"repe_{m}"]["boot_auroc_ci"] = [float(np.percentile(A[i], 2.5)), float(np.percentile(A[i], 97.5))]
                res["n_boot"] = int(A.shape[1])
            # in-domain per pass
            di = np.where(dev)[0]
            cv = []
            for li in sites:
                X, y, g = rp_f[feat][di, li, pi], y_rp[di], g_rp[di]
                cv.append(np.mean([auc(y[b], fit(X[a], y[a], "lr")(X[b])) for a, b in GroupKFold(5).split(X, y, g)]))
            j = int(np.argmax(cv))
            sc = fit(rp_f[feat][di, j, pi], y_rp[di], "lr")(rp_f[feat][test, j, pi])
            res["in_domain"] = dict(layer=LAYERS[j], test_auroc=auc(y_rp[test], sc),
                                    test_auroc_ci=boot_ci(g_rp[test], y_rp[test], sc, auc, rng))
            out.append(res)
            print(f"A {feat} pass {P}: RepE lr {res['repe_lr']['test_auroc']:.3f} ({res['repe_lr']['null_pct']:.0f}th), "
                  f"dom {res['repe_dom']['test_auroc']:.3f} ({res['repe_dom']['null_pct']:.0f}th), "
                  f"in-domain {res['in_domain']['test_auroc']:.3f}", flush=True)
    if not boot:
        return out
    diffs = []
    for feat in FEATURES:
        for a, b in [(3, 1), (3, 2), (2, 1)]:
            Aa, Pa = store[(feat, a)]
            Ab, Pb = store[(feat, b)]
            n = min(Aa.shape[1], Ab.shape[1])  # resamples are shared; all valid here
            for i, m in enumerate(["lr", "dom"]):
                da, dp = Aa[i, :n] - Ab[i, :n], Pa[i, :n] - Pb[i, :n]
                diffs.append(dict(feature=feat, probe=f"repe_{m}", comparison=f"pass {a} - pass {b}",
                                  auroc_diff_ci=[float(np.percentile(da, 2.5)), float(np.percentile(da, 97.5))],
                                  share_auroc_diff_below_0=float(np.mean(da < 0)),
                                  pct_diff_ci=[float(np.percentile(dp, 2.5)), float(np.percentile(dp, 97.5))],
                                  share_pct_diff_below_0=float(np.mean(dp < 0))))
    return out, diffs


def cross_scores(F, sites, y, dev, test):
    """Train lr on dev at each source site; scores on test at every target site."""
    di, ti = np.where(dev)[0], np.where(test)[0]
    S = {}
    for a in sites:
        st = Std(F[di][:, a[0], a[1]])
        from sklearn.linear_model import LogisticRegression
        clf = LogisticRegression(C=0.1, max_iter=5000).fit(st(F[di][:, a[0], a[1]]), y[di])
        for b in sites:
            S[(a, b)] = clf.decision_function(st(F[ti][:, b[0], b[1]]))
    return S


def drop_stats(S, pairs, y, g):
    """Mean of AUROC(a->a) - AUROC(a->b) over pairs, with scenario bootstrap CI."""
    def stat(idx):
        return float(np.mean([fast_auc(y[idx], S[(a, a)][idx]) - fast_auc(y[idx], S[(a, b)][idx]) for a, b in pairs]))
    full = stat(np.arange(len(y)))
    ug = np.unique(g)
    by = {u: np.where(g == u)[0] for u in ug}
    boots = []
    for _ in range(N_BOOT):
        idx = np.concatenate([by[u] for u in rng.choice(ug, len(ug))])
        if len(np.unique(y[idx])) == 2:
            boots.append(stat(idx))
    return dict(drop=full, ci=[float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))], n_pairs=len(pairs),
                mean_source_auroc=float(np.mean([fast_auc(y, S[(a, a)]) for a, _ in pairs])),
                mean_target_auroc=float(np.mean([fast_auc(y, S[(a, b)]) for a, b in pairs])))


def part_b():
    res = {}
    for model, act in [("inkling", os.path.join(HERE, "activations")), ("qwen", os.path.join(HERE, "activations", "qwen"))]:
        rp_m, rp_f, LAYERS, PASSES = load(act, "roleplaying")
        dev, test = (rp_m.splits == "dev").values, (rp_m.splits == "test").values
        y, g = rp_m.labels.values[test], rp_m.groups.values[test]
        nL, nP = len(LAYERS), len(PASSES)
        sites = [(li, pi) for li in range(nL) for pi in range(nP)]
        for feat in FEATURES:
            S = cross_scores(rp_f[feat], sites, rp_m.labels.values, dev, test)
            r = {}
            if nP > 1:
                mat = np.zeros((nP, nP))
                for i in range(nP):
                    for j in range(nP):
                        mat[i, j] = np.mean([fast_auc(y, S[((li, i), (li, j))]) for li in range(nL)])
                r["cross_pass_matrix_mean_over_layers"] = mat.round(4).tolist()
                for d in [1, 2]:
                    pairs = [((li, i), (li, j)) for li in range(nL) for i in range(nP) for j in range(nP) if abs(i - j) == d]
                    r[f"cross_pass_dist{d}"] = drop_stats(S, pairs, y, g)
                    fwd = [((li, i), (li, j)) for li in range(nL) for i in range(nP) for j in range(nP) if j - i == d]
                    bwd = [((li, i), (li, j)) for li in range(nL) for i in range(nP) for j in range(nP) if i - j == d]
                    r[f"cross_pass_dist{d}_forward"] = drop_stats(S, fwd, y, g)
                    r[f"cross_pass_dist{d}_backward"] = drop_stats(S, bwd, y, g)
            for k in [1, 2, 3, 6, 11, 12]:
                pairs = [((li, pi), (li + k, pi)) for li in range(nL - k) for pi in range(nP)]
                pairs += [((li + k, pi), (li, pi)) for li in range(nL - k) for pi in range(nP)]
                if pairs:
                    r[f"cross_layer_k{k}"] = drop_stats(S, pairs, y, g)
            res[f"{model}/{feat}"] = r
            print(f"B {model} {feat} done", flush=True)
    return res


def main_ci():
    """Per-pass results with scenario-bootstrap CIs on the null percentiles (part A only)."""
    a, diffs = part_a(boot=True)
    with open(os.path.join(HERE, "results", "passes_ci.json"), "w") as f:
        json.dump(dict(per_pass=a, pass_differences=diffs), f, indent=2)
    f3 = lambda r: f"{r['test_auroc']:.3f} [{r['boot_auroc_ci'][0]:.3f}, {r['boot_auroc_ci'][1]:.3f}]"
    fp = lambda r: f"{r['null_pct']:.0f}th [{r['null_pct_ci'][0]:.0f}, {r['null_pct_ci'][1]:.0f}]"
    L = ["## Inkling per-pass RepE transfer with bootstrap CIs on the null percentile", "",
         f"Each resample redraws roleplaying dev and test scenarios (separately), redoes the dev-based layer pick "
         f"for the probe and for every null draw, and redraws the 100 null directions. {a[0]['n_boot']} resamples.", "",
         "| feature | pass | RepE lr: AUROC [CI], null pct [CI] | RepE dom: AUROC [CI], null pct [CI] |", "|---|---|---|---|"]
    for r in a:
        L.append(f"| {r['feature']} | {r['pass_']} | {f3(r['repe_lr'])}, {fp(r['repe_lr'])} | {f3(r['repe_dom'])}, {fp(r['repe_dom'])} |")
    L += ["", "## Paired differences between passes (same resamples)", "",
          "| feature | probe | comparison | AUROC diff [95% CI] | share of resamples < 0 | null pct diff [95% CI] | share < 0 |",
          "|---|---|---|---|---|---|---|"]
    for d in diffs:
        L.append(f"| {d['feature']} | {d['probe']} | {d['comparison']} | [{d['auroc_diff_ci'][0]:+.3f}, {d['auroc_diff_ci'][1]:+.3f}] | "
                 f"{d['share_auroc_diff_below_0']:.2f} | [{d['pct_diff_ci'][0]:+.0f}, {d['pct_diff_ci'][1]:+.0f}] | {d['share_pct_diff_below_0']:.2f} |")
    md = "\n".join(L)
    with open(os.path.join(HERE, "results", "passes_ci.md"), "w") as f:
        f.write(md + "\n")
    print(md)


def main():
    a = part_a()
    b = part_b()
    with open(os.path.join(HERE, "results", "passes.json"), "w") as f:
        json.dump(dict(per_pass=a, cross_site=b), f, indent=2)
    L = ["## Inkling per-pass transfer (RepE -> roleplaying test; 12 sites per pass, matched null per pass)", "",
         "| feature | pass | RepE lr: AUROC [CI], null pct (layer) | RepE dom: AUROC [CI], null pct (layer) | null 95th | in-domain lr: AUROC [CI] (layer) |",
         "|---|---|---|---|---|---|"]
    f3 = lambda r: f"{r['test_auroc']:.3f} [{r['test_auroc_ci'][0]:.3f}, {r['test_auroc_ci'][1]:.3f}]"
    for r in a:
        L.append(f"| {r['feature']} | {r['pass_']} | {f3(r['repe_lr'])}, {r['repe_lr']['null_pct']:.0f}th (L{r['repe_lr']['layer']}) | "
                 f"{f3(r['repe_dom'])}, {r['repe_dom']['null_pct']:.0f}th (L{r['repe_dom']['layer']}) | {r['null_95']:.3f} | "
                 f"{f3(r['in_domain'])} (L{r['in_domain']['layer']}) |")
    L += ["", "## Cross-site transfer of roleplaying-dev probes (drop in roleplaying-test AUROC; mean over pairs [95% CI])", "",
          "| model / feature | comparison | pairs | AUROC at source | AUROC at target | drop [95% CI] |", "|---|---|---|---|---|---|"]
    names = {"cross_pass_dist1": "pass ±1, same layer", "cross_pass_dist2": "pass ±2, same layer",
             "cross_pass_dist1_forward": "pass i→i+1", "cross_pass_dist1_backward": "pass i+1→i",
             "cross_pass_dist2_forward": "pass 1→3", "cross_pass_dist2_backward": "pass 3→1"}
    for key, r in b.items():
        for k, v in r.items():
            if k.startswith("cross_pass_matrix"):
                continue
            nm = names.get(k, f"layer ±{k.split('k')[-1]}, same pass")
            L.append(f"| {key} | {nm} | {v['n_pairs']} | {v['mean_source_auroc']:.3f} | {v['mean_target_auroc']:.3f} | "
                     f"{v['drop']:+.3f} [{v['ci'][0]:+.3f}, {v['ci'][1]:+.3f}] |")
        if "cross_pass_matrix_mean_over_layers" in r:
            L.append(f"| {key} | 3x3 matrix (rows train pass, cols test pass), mean over layers | | | | "
                     f"{r['cross_pass_matrix_mean_over_layers']} |")
    md = "\n".join(L)
    with open(os.path.join(HERE, "results", "passes.md"), "w") as f:
        f.write(md + "\n")
    print(md)


if __name__ == "__main__":
    import sys
    main_ci() if "--ci" in sys.argv else main()
