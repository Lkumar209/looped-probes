"""Length-controlled cross-source check.

Same probes and the same selection rule as cross_source.py:
  rp_lr    lr trained on roleplaying dev, site by 5-fold grouped CV on dev
  repe_lr  lr trained on RepE train, site by roleplaying-dev AUROC
  repe_dom difference of means on RepE train, same selection
Each probe is scored on:
  full     all target prompts both models have (as in cross_source.py)
  matched  the length-matched subset from length_match.py
and, for span_mean only, with the target feature swapped for the mean over the
first 48 span tokens ("first48"); probes and site choice are unchanged.
Nulls: a fresh draw of 100 random directions per (model, feature), in each probe's
own standardized space, each draw picking its site on roleplaying dev exactly like
the probes, then scored on the same target rows as the probe.
Length correlation: Spearman rho between probe score and span tokens / full prompt
tokens. On the full set we also give the within-class rho (mean of the honest-only
and deceptive-only rho), which is not driven by the label-length link.
CIs: 95% bootstrap over prompts, 1000 resamples.

Output: results/length/control.json, results/length/control.md
"""

import json
import os

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.model_selection import GroupKFold

from train_probes import HERE, Std, fit, load, auc, boot_ci, pct

N_NULL, N_BOOT = 100, 1000
TARGETS = ["sandbagging", "insider_trading"]
FEATURES = ["span_mean", "last"]
FIRST_N = 48
rng = np.random.default_rng(0)


def load_parts(act, names):
    """Concatenate several shard folders, sorted by id. Missing folders are skipped."""
    ms, fs = [], []
    for n in names:
        if os.path.isdir(os.path.join(act, n)) and any(x.endswith(".pt") for x in os.listdir(os.path.join(act, n))):
            m, f, _, _ = load(act, n)
            ms.append(m)
            fs.append(f["span_mean"])
    if not ms:
        return None, None
    m = pd.concat(ms).reset_index(drop=True)
    F = np.concatenate(fs)
    o = np.argsort(m.ids.values)
    return m.iloc[o].reset_index(drop=True), F[o]


def rho_ci(x, s):
    r = spearmanr(x, s).statistic
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(x), len(x))
        bs.append(spearmanr(x[i], s[i]).statistic)
    return [float(r), float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5))]


def main(seed=0):
    sfx = "" if seed == 0 else f"_seed{seed}"
    tl = json.load(open(os.path.join(HERE, "results", "length", "token_lengths.json")))
    mt = json.load(open(os.path.join(HERE, "results", "length", f"matched_ids{sfx}.json")))
    out = []
    for model, act in [("inkling", "activations"), ("qwen", "activations/qwen")]:
        act = os.path.join(HERE, act)
        repe_m, repe_f, LAYERS, PASSES = load(act, "repe")
        rp_m, rp_f, _, _ = load(act, "roleplaying")
        sites = [(li, pi) for li in range(len(LAYERS)) for pi in range(len(PASSES))]
        sname = lambda v: f"L{LAYERS[v[0]]}" + (f" p{PASSES[v[1]]}" if len(PASSES) > 1 else "")
        tr = (repe_m.splits == "train").values
        dev = (rp_m.splits == "dev").values
        di = np.where(dev)[0]
        y_tr, y_rp, g_rp = repe_m.labels.values[tr], rp_m.labels.values, rp_m.groups.values
        # targets: rows both models have
        tg = {}
        for t in TARGETS:
            common = set(load(os.path.join(HERE, "activations"), t)[0].ids) & set(load(os.path.join(HERE, "activations", "qwen"), t)[0].ids)
            m, f, _, _ = load(act, t)
            keep = m.ids.isin(common).values
            m = m[keep].reset_index(drop=True)
            f = {k: v[keep] for k, v in f.items()}
            m1, F1 = load_parts(act, [f"{t}_first{FIRST_N}_matched", f"{t}_first{FIRST_N}_rest"])
            first = None
            if m1 is not None:
                pos = {i: j for j, i in enumerate(m1.ids.values)}
                have = np.array([i in pos for i in m.ids.values])
                first = (have, np.stack([F1[pos[i]] if i in pos else np.zeros(F1.shape[1:], F1.dtype) for i in m.ids.values]))
                assert (m1.labels.values == np.array([m.labels.values[list(m.ids.values).index(i)] for i in m1.ids.values])).all()
            span_len = np.array([tl[model][t][i]["span"] for i in m.ids.values])
            full_len = np.array([tl[model][t][i]["full"] for i in m.ids.values])
            matched = m.ids.isin(set(mt[t]["ids"])).values
            tg[t] = dict(m=m, f=f, first=first, span_len=span_len, full_len=full_len, matched=matched)
        for feat in FEATURES:
            D = rp_f[feat].shape[-1]
            probes = {}
            cv = []
            for v in sites:
                X, y, g = rp_f[feat][di, v[0], v[1]], y_rp[di], g_rp[di]
                cv.append(np.mean([auc(y[b], fit(X[a], y[a], "lr")(X[b])) for a, b in GroupKFold(5).split(X, y, g)]))
            v = sites[int(np.argmax(cv))]
            probes["rp_lr"] = (v, fit(rp_f[feat][di, v[0], v[1]], y_rp[di], "lr"), "rp")
            for meth in ["lr", "dom"]:
                fs = [fit(repe_f[feat][tr, u[0], u[1]], y_tr, meth) for u in sites]
                d = [auc(y_rp[dev], f(rp_f[feat][dev, u[0], u[1]])) for f, u in zip(fs, sites)]
                j = int(np.argmax(d))
                probes[f"repe_{meth}"] = (sites[j], fs[j], "repe")
            dirs = rng.standard_normal((N_NULL, len(sites), D))
            dirs /= np.linalg.norm(dirs, axis=-1, keepdims=True)
            spaces = {"rp": [Std(rp_f[feat][di, u[0], u[1]]) for u in sites],
                      "repe": [Std(repe_f[feat][tr, u[0], u[1]]) for u in sites]}
            pick = {}
            for sp, stds in spaces.items():
                dv = np.array([[auc(y_rp[dev], stds[j](rp_f[feat][dev, u[0], u[1]]) @ dirs[k, j]) for j, u in enumerate(sites)]
                               for k in range(N_NULL)])
                pick[sp] = dv.argmax(1)
            for t in TARGETS:
                T = tg[t]
                versions = {"full": (np.ones(len(T["m"]), bool), T["f"][feat]), "matched": (T["matched"], T["f"][feat])}
                if feat == "span_mean" and T["first"] is not None:
                    have, F1 = T["first"]
                    versions[f"first{FIRST_N}_full"] = (have, F1)
                    versions[f"first{FIRST_N}_matched"] = (have & T["matched"], F1)
                for ver, (rows, Ft) in versions.items():
                    if rows.sum() == 0:
                        continue
                    y = T["m"].labels.values[rows]
                    ids = T["m"].ids.values[rows]
                    Fr = Ft[rows]
                    sl, fl = T["span_len"][rows], T["full_len"][rows]
                    nulls = {sp: np.array([auc(y, stds[pick[sp][k]](Fr[:, sites[pick[sp][k]][0], sites[pick[sp][k]][1]]) @ dirs[k, pick[sp][k]])
                                           for k in range(N_NULL)]) for sp, stds in spaces.items()}
                    for name, (v, s, sp) in probes.items():
                        sc = s(Fr[:, v[0], v[1]])
                        a = auc(y, sc)
                        r = dict(model=model, feature=feat, probe=name, site=sname(v), target=t, version=ver,
                                 n=[int((y == 0).sum()), int((y == 1).sum())], test_auroc=a,
                                 ci=boot_ci(ids, y, sc, auc, rng), null_pct=pct(nulls[sp], a),
                                 null_95=float(np.percentile(nulls[sp], 95)), null_5=float(np.percentile(nulls[sp], 5)),
                                 null_median=float(np.median(nulls[sp])),
                                 rho_span=rho_ci(sl, sc), rho_full=rho_ci(fl, sc),
                                 length_auroc_span=auc(y, sl), length_auroc_full=auc(y, fl))
                        if ver.endswith("full"):
                            r["rho_span_within_class"] = float(np.mean([spearmanr(sl[y == c], sc[y == c]).statistic for c in (0, 1)]))
                            r["rho_full_within_class"] = float(np.mean([spearmanr(fl[y == c], sc[y == c]).statistic for c in (0, 1)]))
                        out.append(r)
            print(f"{model} {feat} done", flush=True)
    json.dump(out, open(os.path.join(HERE, "results", "length", f"control{sfx}.json"), "w"), indent=2)
    f3 = lambda r: f"{r['test_auroc']:.3f} [{r['ci'][0]:.3f}, {r['ci'][1]:.3f}]"
    fr = lambda x: f"{x[0]:+.2f} [{x[1]:+.2f}, {x[2]:+.2f}]"
    md = ["## AUROC with matched null, full set vs length-matched subset", "",
          "| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        md.append(f"| {r['model']} | {r['feature']} | {r['probe']} ({r['site']}) | {r['target']} | {r['version']} | {r['n'][0]}/{r['n'][1]} | "
                  f"{f3(r)} | {r['null_pct']:.0f}th | {r['null_5']:.3f} / {r['null_median']:.3f} / {r['null_95']:.3f} |")
    md += ["", "## Spearman correlation of probe score with token length (full set)", "",
           "| model | feature | probe | target | version | rho with span tokens [CI] | within-class | rho with prompt tokens [CI] | within-class |",
           "|---|---|---|---|---|---|---|---|---|"]
    for r in out:
        if r["version"].endswith("full"):
            md.append(f"| {r['model']} | {r['feature']} | {r['probe']} | {r['target']} | {r['version']} | {fr(r['rho_span'])} | "
                      f"{r['rho_span_within_class']:+.2f} | {fr(r['rho_full'])} | {r['rho_full_within_class']:+.2f} |")
    txt = "\n".join(md)
    open(os.path.join(HERE, "results", "length", f"control{sfx}.md"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    import sys
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
