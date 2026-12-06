"""Activation norm per pass (Inkling), for workstream 1.2 and 3.3.

For every loop layer and pass: mean L2 norm of the feature vector (span mean and last token)
over roleplaying prompts, with a 95% bootstrap CI over scenarios, and the share of squared norm
in coordinate 2027 (Goodfire's outlier coordinate; 0-indexed here, it is "coordinate 2027 of 2304"
in their text; we did not confirm their indexing, so we also report the top coordinate).
Output: results/pass_norms.{csv,md}
"""
import os
import numpy as np
import pandas as pd
from train_probes import HERE, load

rng = np.random.default_rng(0)
m, f, LAYERS, PASSES = load(os.path.join(HERE, "activations"), "roleplaying")
g = m.groups.values
ug = np.unique(g)
by = [np.where(g == u)[0] for u in ug]
rows = []
for feat in ["span_mean", "last"]:
    F = f[feat]
    for li, L in enumerate(LAYERS):
        for pi, P in enumerate(PASSES):
            X = F[:, li, pi]
            n = np.linalg.norm(X, axis=1)
            bs = [n[np.concatenate([by[k] for k in rng.integers(0, len(ug), len(ug))])].mean() for _ in range(1000)]
            sq = X ** 2
            share = sq.sum(0) / sq.sum()
            top = int(share.argmax())
            rows.append(dict(feature=feat, layer=L, pass_=P, mean_norm=n.mean(), ci_lo=np.percentile(bs, 2.5),
                             ci_hi=np.percentile(bs, 97.5), share_2027=share[2027], top_coord=top, top_share=share[top],
                             mean_2027=X[:, 2027].mean()))
d = pd.DataFrame(rows)
d.to_csv(os.path.join(HERE, "results", "pass_norms.csv"), index=False)
md = ["# Activation norm per pass (Inkling, roleplaying, all 737 prompts; 95% CI over scenarios)", ""]
for feat in ["span_mean", "last"]:
    md += [f"## {feat}", "", "| layer | " + " | ".join(f"pass {p}: norm [CI], coord-2027 share, its mean" for p in PASSES) + " | top coord (share) at pass 3 |",
           "|" + "---|" * (2 + len(PASSES))]
    for L in LAYERS:
        s = d[(d.feature == feat) & (d.layer == L)].sort_values("pass_")
        cells = [f"{r.mean_norm:.0f} [{r.ci_lo:.0f}, {r.ci_hi:.0f}], {r.share_2027:.2f}, {r.mean_2027:+.1f}" for r in s.itertuples()]
        r3 = s.iloc[-1]
        md.append(f"| L{L} | " + " | ".join(cells) + f" | {r3.top_coord} ({r3.top_share:.2f}) |")
    md.append("")
open(os.path.join(HERE, "results", "pass_norms.md"), "w").write("\n".join(md))
print("\n".join(md))
