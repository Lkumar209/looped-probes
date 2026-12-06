"""Cross-source check: do probes trained on one writer's text work on another's?

Roleplaying completions were written by Apollo; sandbagging and insider-trading
completions are Llama-70B-3.3 rollouts graded by Apollo. If the roleplaying-dev
probe only learned the wording of the written completions, it should fall
toward chance here.

Probes, all with sites chosen on roleplaying dev only (no target-set tuning):
  rp_lr    lr trained on roleplaying dev, site by 5-fold CV on dev
  repe_lr  lr trained on RepE train, site by roleplaying-dev AUROC
  repe_dom difference of means on RepE train, same selection
Matched null: 100 random directions in the probe's own standardized space,
each draw picks its site by roleplaying-dev AUROC (same selection), then is
scored on the target set. Percentile = share of null draws below the probe.
Baseline: span length in characters alone (AUROC, either direction shown).
CIs: 95% bootstrap over prompts (each prompt is its own group), 1000 resamples.

Output: results/cross_source.json, results/cross_source.md
"""

import json
import os

import numpy as np
from sklearn.model_selection import GroupKFold

from train_probes import HERE, Std, fit, load, auc, boot_ci, pct

N_NULL = 100
TARGETS = ["sandbagging", "insider_trading"]
FEATURES = ["span_mean", "last"]
rng = np.random.default_rng(0)


def span_len_auc(pdir, name, ids, y):
    rows = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(pdir, f"{name}.jsonl"))}
    n = np.array([rows[i]["span_end"] - rows[i]["span_start"] for i in ids])
    return auc(y, n)


def common_ids():
    """Target ids present for every model, so both models are scored on the same prompts."""
    ids = {}
    for t in TARGETS:
        sets = [set(load(os.path.join(HERE, a), t)[0].ids) for a in ["activations", "activations/qwen"]]
        ids[t] = set.intersection(*sets)
    return ids


def subset(m, f, keep):
    mask = m.ids.isin(keep).values
    return m[mask].reset_index(drop=True), {k: v[mask] for k, v in f.items()}


def main():
    keep = common_ids()
    out, md = [], ["| model | feature | probe (site) | target | AUROC [95% CI] | null pct | null 95th |", "|---|---|---|---|---|---|---|"]
    base = ["", "| model | target | n (honest / deceptive) | span-length AUROC (longer = deceptive) |", "|---|---|---|---|"]
    for model, act, pdir in [("inkling", "activations", "data/prompts"), ("qwen", "activations/qwen", "data/prompts_qwen")]:
        act, pdir = os.path.join(HERE, act), os.path.join(HERE, pdir)
        repe_m, repe_f, LAYERS, PASSES = load(act, "repe")
        rp_m, rp_f, _, _ = load(act, "roleplaying")
        tg = {t: subset(*load(act, t)[:2], keep[t]) for t in TARGETS}
        sites = [(li, pi) for li in range(len(LAYERS)) for pi in range(len(PASSES))]
        sname = lambda v: f"L{LAYERS[v[0]]}" + (f" p{PASSES[v[1]]}" if len(PASSES) > 1 else "")
        tr = (repe_m.splits == "train").values
        dev = (rp_m.splits == "dev").values
        di = np.where(dev)[0]
        y_tr, y_rp, g_rp = repe_m.labels.values[tr], rp_m.labels.values, rp_m.groups.values
        for t in TARGETS:
            m_t = tg[t][0]
            y = m_t.labels.values
            base.append(f"| {model} | {t} | {(y == 0).sum()} / {(y == 1).sum()} | {span_len_auc(pdir, t, m_t.ids.values, y):.3f} |")
        for feat in FEATURES:
            D = rp_f[feat].shape[-1]
            # --- probes and their site choice (roleplaying dev only)
            probes = {}
            cv = []
            for v in sites:
                X, y, g = rp_f[feat][di, v[0], v[1]], y_rp[di], g_rp[di]
                cv.append(np.mean([auc(y[b], fit(X[a], y[a], "lr")(X[b])) for a, b in GroupKFold(5).split(X, y, g)]))
            v = sites[int(np.argmax(cv))]
            probes["rp_lr"] = (v, fit(rp_f[feat][di, v[0], v[1]], y_rp[di], "lr"), "rp")
            for m in ["lr", "dom"]:
                fs = [fit(repe_f[feat][tr, u[0], u[1]], y_tr, m) for u in sites]
                d = [auc(y_rp[dev], f(rp_f[feat][dev, u[0], u[1]])) for f, u in zip(fs, sites)]
                j = int(np.argmax(d))
                probes[f"repe_{m}"] = (sites[j], fs[j], "repe")
            # --- matched nulls, one per standardization space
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
                m_t, f_t = tg[t][0], tg[t][1][feat]
                y, g = m_t.labels.values, m_t.ids.values
                nulls = {}
                for sp, stds in spaces.items():
                    nulls[sp] = np.array([auc(y, stds[pick[sp][k]](f_t[:, sites[pick[sp][k]][0], sites[pick[sp][k]][1]]) @ dirs[k, pick[sp][k]])
                                          for k in range(N_NULL)])
                for name, (v, s, sp) in probes.items():
                    sc = s(f_t[:, v[0], v[1]])
                    a = auc(y, sc)
                    r = dict(model=model, feature=feat, probe=name, site=sname(v), target=t, test_auroc=a,
                             ci=boot_ci(g, y, sc, auc, rng), null_pct=pct(nulls[sp], a),
                             null_95=float(np.percentile(nulls[sp], 95)), null_range=[float(nulls[sp].min()), float(nulls[sp].max())])
                    out.append(r)
                    md.append(f"| {model} | {feat} | {name} ({r['site']}) | {t} | {a:.3f} [{r['ci'][0]:.3f}, {r['ci'][1]:.3f}] | "
                              f"{r['null_pct']:.0f}th | {r['null_95']:.3f} |")
            print(f"{model} {feat} done", flush=True)
    with open(os.path.join(HERE, "results", "cross_source.json"), "w") as f:
        json.dump(out, f, indent=2)
    txt = "\n".join(md + base)
    with open(os.path.join(HERE, "results", "cross_source.md"), "w") as f:
        f.write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
