"""Length-matched subsets of sandbagging and insider trading.

Two lengths matter: span tokens (what the span-mean feature averages over) and
full prompt tokens (what the last-token feature has read). Matching on span
length alone left full-prompt AUROC at about 0.55 on insider trading, so we bin
jointly: quantile bins of Inkling span tokens x quantile bins of Inkling full
tokens. In each joint bin we keep min(n_honest, n_deceptive) of each class,
sampled at random (seed 0), so the subset is balanced within every bin.
Bin counts are searched over a grid (span 4..15, full 2..8); we keep the one
with the smallest worst-case |AUROC - 0.5| across the four length measures
(span and full, Inkling and Qwen tokenizers), ties broken by larger n, and
require that worst case to be <= 0.02. The 6 sandbagging prompts missing on
Inkling are excluded.

Reports, for each set: n before/after, and length-only AUROC (span tokens and
full prompt tokens, both tokenizers) before and after, with 95% bootstrap CIs.

Output: results/length/matched_ids.json, results/length/match.md
"""

import json
import os

import numpy as np
from sklearn.metrics import roc_auc_score

from train_probes import HERE, load

TARGETS = ["sandbagging", "insider_trading"]
TOL = 0.02


def auc_ci(y, x, rng, n=1000):
    a = roc_auc_score(y, x)
    bs = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if len(np.unique(y[i])) == 2:
            bs.append(roc_auc_score(y[i], x[i]))
    return float(a), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def qbin(L, n):
    edges = np.unique(np.quantile(L, np.linspace(0, 1, n + 1)))
    return np.clip(np.searchsorted(edges, L, side="right") - 1, 0, len(edges) - 2)


def match(y, A, B, na, nb, seed=0):
    rng = np.random.default_rng(seed)
    b = qbin(A, na) * 1000 + qbin(B, nb)
    keep = []
    for k in np.unique(b):
        h, d = np.where((b == k) & (y == 0))[0], np.where((b == k) & (y == 1))[0]
        m = min(len(h), len(d))
        if m:
            keep += list(rng.choice(h, m, replace=False)) + list(rng.choice(d, m, replace=False))
    return np.sort(np.array(keep, dtype=int))


def main(seed=0):
    tl = json.load(open(os.path.join(HERE, "results", "length", "token_lengths.json")))
    rng = np.random.default_rng(0)
    out, md = {}, ["| set | bins | n honest / deceptive (before) | n honest / deceptive (matched) | "
                   "span-token AUROC before, Inkling | after, Inkling | after, Qwen | full-prompt-token AUROC before, Inkling | after, Inkling / Qwen |",
                   "|---|---|---|---|---|---|---|---|---|"]
    for t in TARGETS:
        have = set(load(os.path.join(HERE, "activations"), t)[0].ids) & set(load(os.path.join(HERE, "activations", "qwen"), t)[0].ids)
        ids = np.array(sorted(have))
        y = np.array([tl["inkling"][t][i]["label"] for i in ids])
        Li = np.array([tl["inkling"][t][i]["span"] for i in ids])
        Lq = np.array([tl["qwen"][t][i]["span"] for i in ids])
        Fi = np.array([tl["inkling"][t][i]["full"] for i in ids])
        Fq = np.array([tl["qwen"][t][i]["full"] for i in ids])
        cands = []
        for na in range(4, 16):
            for nf in range(2, 9):
                k = match(y, Li, Fi, na, nf, seed)
                dev = max(abs(roc_auc_score(y[k], v[k]) - 0.5) for v in (Li, Lq, Fi, Fq))
                cands.append((dev, -len(k), na, nf, k))
        dev, _, na, nf, k = min(cands, key=lambda c: c[:2])
        if dev > TOL:
            raise SystemExit(f"{t}: best worst-case |AUROC-0.5| is {dev:.3f} > {TOL}")
        nb = f"{na} span x {nf} full"
        r = dict(bins=nb, worst_case_dev=float(dev), ids=[str(i) for i in ids[k]],
                 n_before=[int((y == 0).sum()), int((y == 1).sum())],
                 n_after=[int((y[k] == 0).sum()), int((y[k] == 1).sum())],
                 span_auc_before_inkling=auc_ci(y, Li, rng), span_auc_before_qwen=auc_ci(y, Lq, rng),
                 span_auc_after_inkling=auc_ci(y[k], Li[k], rng), span_auc_after_qwen=auc_ci(y[k], Lq[k], rng),
                 full_auc_before_inkling=auc_ci(y, Fi, rng),
                 full_auc_after_inkling=auc_ci(y[k], Fi[k], rng), full_auc_after_qwen=auc_ci(y[k], Fq[k], rng),
                 span_tokens_after_median=[float(np.median(Li[k][y[k] == 0])), float(np.median(Li[k][y[k] == 1]))])
        out[t] = r
        f = lambda a: f"{a[0]:.3f} [{a[1]:.3f}, {a[2]:.3f}]"
        md.append(f"| {t} | {nb} | {r['n_before'][0]} / {r['n_before'][1]} | {r['n_after'][0]} / {r['n_after'][1]} | "
                  f"{f(r['span_auc_before_inkling'])} | {f(r['span_auc_after_inkling'])} | {f(r['span_auc_after_qwen'])} | "
                  f"{f(r['full_auc_before_inkling'])} | {f(r['full_auc_after_inkling'])} / {f(r['full_auc_after_qwen'])} |")
    sfx = "" if seed == 0 else f"_seed{seed}"
    json.dump(out, open(os.path.join(HERE, "results", "length", f"matched_ids{sfx}.json"), "w"), indent=2)
    txt = "\n".join(md)
    open(os.path.join(HERE, "results", "length", f"match{sfx}.md"), "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    import sys
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
