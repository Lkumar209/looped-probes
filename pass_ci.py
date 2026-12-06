"""Paired bootstrap CIs for the pass comparisons in pass_analysis.py (Inkling, mixture seed 0).

For each site, the same lr probes as pass_analysis.py part A:
  held-in   all-source mixture probe, AUROC on each source's held-in test split
  held-out  fold probe (3 training sources), AUROC on all rows of the held-out source
Statistic per (eval kind, source): mean over the 12 layers of AUROC at pass p, and the paired
differences pass2-pass1, pass3-pass1, pass3-pass2. Also the best layer per pass.
Bootstrap: 1000 resamples of groups within each source; probes fixed.
Output: results/passes_mix/pass_ci_{feature}.md / .json
"""
import argparse
import json
import os

import numpy as np

from main_mixture import SOURCES, auc_cols, draw_mixture, heldin_split, load_model
from pass_analysis import fit_lr
from train_probes import HERE

N_BOOT = 1000


def main(feature):
    meta, F, LAYERS, PASSES = load_model("inkling", feature, "matched")
    sites = [(l, p) for l in LAYERS for p in PASSES]
    split = heldin_split(meta)
    y = meta.labels.values.astype(float)
    src, grp = meta.source.values, meta.sgroup.values
    mix_all = draw_mixture(meta, split, SOURCES, 0)
    out = {}
    rng = np.random.default_rng(0)
    for kind in ["held-in", "held-out"]:
        for t in SOURCES:
            rows = np.where((src == t) & (split == "hi_test"))[0] if kind == "held-in" else np.where(src == t)[0]
            mix = mix_all if kind == "held-in" else draw_mixture(meta, split, [s for s in SOURCES if s != t], 0)
            S = np.stack([fit_lr(F[mix, i].astype(np.float64), y[mix])(F[rows, i].astype(np.float64)) for i in range(len(sites))], 1)
            yy = y[rows]
            ug, inv = np.unique(grp[rows], return_inverse=True)
            mem = [np.where(inv == g)[0] for g in range(len(ug))]

            def stat(idx):
                a = auc_cols(yy[idx], S[idx]).reshape(len(LAYERS), len(PASSES))
                m = a.mean(0)
                return np.concatenate([m, [m[1] - m[0], m[2] - m[0], m[2] - m[1]], a.max(0)])
            pt = stat(np.arange(len(rows)))
            bs = []
            while len(bs) < N_BOOT:
                idx = np.concatenate([mem[g] for g in rng.integers(0, len(ug), len(ug))])
                if len(np.unique(yy[idx])) == 2:
                    bs.append(stat(idx))
            lo, hi = np.percentile(np.array(bs), [2.5, 97.5], axis=0)
            names = ["mean p1", "mean p2", "mean p3", "p2-p1", "p3-p1", "p3-p2", "best p1", "best p2", "best p3"]
            out[f"{kind}/{t}"] = {n: [float(pt[k]), float(lo[k]), float(hi[k])] for k, n in enumerate(names)}
            print(kind, t, {n: round(v[0], 3) for n, v in out[f"{kind}/{t}"].items()}, flush=True)
    os.makedirs(os.path.join(HERE, "results", "passes_mix"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "results", "passes_mix", f"pass_ci_{feature}.json"), "w"), indent=1)
    f = lambda v: f"{v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}]"
    fd = lambda v: f"{v[0]:+.3f} [{v[1]:+.3f}, {v[2]:+.3f}]"
    md = [f"# Inkling, mixture lr probes by pass ({feature}); mean over 12 layers; paired 95% bootstrap CIs (1000, groups)", "",
          "| eval | source | pass 1 | pass 2 | pass 3 | p2 - p1 | p3 - p1 | p3 - p2 | best layer p1 / p2 / p3 |", "|---|---|---|---|---|---|---|---|---|"]
    for k, v in out.items():
        kind, t = k.split("/")
        md.append(f"| {kind} | {t} | {f(v['mean p1'])} | {f(v['mean p2'])} | {f(v['mean p3'])} | {fd(v['p2-p1'])} | {fd(v['p3-p1'])} | {fd(v['p3-p2'])} | "
                  f"{v['best p1'][0]:.3f} / {v['best p2'][0]:.3f} / {v['best p3'][0]:.3f} |")
    open(os.path.join(HERE, "results", "passes_mix", f"pass_ci_{feature}.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--feature", default="span_mean")
    main(ap.parse_args().feature)
