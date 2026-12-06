"""Workstream 2, stage 2: tables and the pre-registered decision rule (results/PREREG.md).

Reads results/main/raw/{inkling,qwen}_{feature}_{subset}.npz from main_mixture.py.

Per model, fold (held-out source) and probe row (sel = primary, lr, dom):
  held-in AUROC   mean over the 3 training sources of AUROC on their held-in test split
  held-out AUROC  AUROC on all rows of the held-out source
  drop            held-in minus held-out
All averaged over the 5 mixture seeds. Delta = drop(inkling) - drop(qwen).

Bootstrap (2000 resamples, seed 0): per source, resample groups with replacement from all of
the source's rows; the held-in test rows are the drawn rows that are in the held-in split. Same
draws for both models, all seeds and probes. Probes and thresholds fixed.

Null percentile: draw k's AUROC is averaged over seeds (same direction set, each seed's own
mixture and site pick); the probe's seed-averaged AUROC is placed among those 100 values.

Recall at 1% FPR: threshold = 99th percentile of honest held-in-test scores pooled over the
training sources (primary), or of Alpaca 'thresh' (secondary). Recall and FPR on the held-out
source (and Alpaca 'fpr_check' FPR for the Alpaca threshold), mean over seeds, CI from the same
bootstrap of the held-out rows with thresholds fixed.

Usage: .venv/bin/python main_table.py --feature span_mean --subset matched
Output: results/main/table_{feature}_{subset}.{md,csv,json}
"""

import argparse
import json
import os

import numpy as np
import pandas as pd

from main_mixture import SOURCES, auc_cols
from train_probes import HERE

N_BOOT = 2000
MODELS = ["inkling", "qwen"]
PROBES = ["sel", "lr", "dom"]


def load_raw(model, feature, subset):
    d = np.load(os.path.join(HERE, "results", "main", "raw", f"{model}_{feature}_{subset}.npz"), allow_pickle=True)  # our own files
    info = json.load(open(os.path.join(HERE, "results", "main", "raw", f"{model}_{feature}_{subset}.json")))
    return d, info


def main(feature, subset):
    raw = {m: load_raw(m, feature, subset) for m in MODELS}
    d0 = raw["inkling"][0]
    for k in ["ids", "source", "label", "group", "split", "fold", "seed"]:
        assert (raw["qwen"][0][k] == d0[k]).all(), f"{k} differs between models"
    src, y, grp, split = d0["source"], d0["label"], d0["group"], d0["split"]
    folds, seeds = d0["fold"], d0["seed"]
    nF, nSeed = len(SOURCES), len(np.unique(seeds))
    rows_of = {t: np.where(src == t)[0] for t in SOURCES}
    hi_of = {t: split[rows_of[t]] == "hi_test" for t in SOURCES}
    # score cube: model x run x probe x N
    S = np.stack([np.stack([raw[m][0][p] for p in PROBES], 1) for m in MODELS])   # (2, R, 3, N)
    R = S.shape[1]

    def aucs(idx_by_src):
        """Return held-in (2,R,3,4 sources) and full-source (2,R,3,4) AUROCs for given row draws."""
        hi = np.zeros((2, R, 3, nF)); full = np.zeros((2, R, 3, nF))
        for j, t in enumerate(SOURCES):
            r = idx_by_src[t]
            rows = rows_of[t][r]
            sc = S[..., rows].reshape(-1, len(rows)).T
            full[..., j] = auc_cols(y[rows], sc).reshape(2, R, 3)
            h = hi_of[t][r]
            hi[..., j] = auc_cols(y[rows[h]], sc[h]).reshape(2, R, 3)
        return hi, full

    def summarize(hi, full):
        """-> held-in, held-out, drop arrays of shape (2 models, 4 folds, 3 probes), seed-averaged."""
        hin = np.zeros((2, nF, 3)); hout = np.zeros((2, nF, 3))
        for f in range(nF):
            rs = np.where(folds == f)[0]
            tr = [j for j in range(nF) if j != f]
            hin[:, f] = hi[:, rs][..., tr].mean(-1).mean(1)
            hout[:, f] = full[:, rs][..., f].mean(1)
        return hin, hout, hin - hout

    ident = {t: np.arange(len(rows_of[t])) for t in SOURCES}
    hin, hout, drop = summarize(*aucs(ident))
    # per-seed drops for spread
    hi0, full0 = aucs(ident)
    seed_drop = np.zeros((2, nF, 3, nSeed))
    for f in range(nF):
        tr = [j for j in range(nF) if j != f]
        for k, rr in enumerate(np.where(folds == f)[0]):
            seed_drop[:, f, :, k] = hi0[:, rr][..., tr].mean(-1) - full0[:, rr, :, f]

    # thresholds (fixed), recall/FPR on held-out source
    thr = np.zeros((2, R, 3, 2))
    al_th, al_ck = np.where(split == "thresh")[0], np.where(split == "fpr_check")[0]
    for r in range(R):
        f = folds[r]
        tr_rows = np.concatenate([rows_of[t][hi_of[t] & (y[rows_of[t]] == 0)] for j, t in enumerate(SOURCES) if j != f])
        thr[:, r, :, 0] = np.percentile(S[:, r][:, :, tr_rows], 99, axis=-1)
        thr[:, r, :, 1] = np.percentile(S[:, r][:, :, al_th], 99, axis=-1)
    al_fpr = (S[..., al_ck] > thr[..., 1][..., None]).mean(-1)          # (2,R,3)

    def rec_fpr(idx_by_src):
        rec = np.zeros((2, nF, 3, 2)); fpr = np.zeros((2, nF, 3, 2))
        for f, t in enumerate(SOURCES):
            rows = rows_of[t][idx_by_src[t]]
            rs = np.where(folds == f)[0]
            sc = S[:, rs][..., rows]                                   # (2, nseed, 3, n)
            for k in range(2):
                fl = sc > thr[:, rs][..., k][..., None]
                rec[:, f, :, k] = fl[..., y[rows] == 1].mean(-1).mean(1)
                fpr[:, f, :, k] = fl[..., y[rows] == 0].mean(-1).mean(1)
        return rec, fpr
    rec, fpr = rec_fpr(ident)

    # bootstrap
    rng = np.random.default_rng(0)
    ug = {t: np.unique(grp[rows_of[t]], return_inverse=True) for t in SOURCES}
    members = {t: [np.where(ug[t][1] == g)[0] for g in range(len(ug[t][0]))] for t in SOURCES}
    B = dict(hin=[], hout=[], drop=[], rec=[], fpr=[])
    b = 0
    while b < N_BOOT:
        draw = {}
        ok = True
        for t in SOURCES:
            gs = rng.integers(0, len(members[t]), len(members[t]))
            idx = np.concatenate([members[t][g] for g in gs])
            yy, hh = y[rows_of[t][idx]], hi_of[t][idx]
            if len(np.unique(yy)) < 2 or len(np.unique(yy[hh])) < 2:
                ok = False
                break
            draw[t] = idx
        if not ok:
            continue
        h1, o1, d1 = summarize(*aucs(draw))
        r1, f1 = rec_fpr(draw)
        for k, v in zip(B, [h1, o1, d1, r1, f1]):
            B[k].append(v)
        b += 1
    B = {k: np.array(v) for k, v in B.items()}
    ci = lambda a: np.percentile(a, [2.5, 97.5], axis=0)

    # nulls: (R, 100, N) per model, seed-averaged AUROC per draw
    null_pct = {}
    for mi, m in enumerate(MODELS):
        Nl = raw[m][0]["null"]                                         # (R, 100, N)
        for f, t in enumerate(SOURCES):
            rs = np.where(folds == f)[0]
            rows = rows_of[t]
            n_out = np.mean([auc_cols(y[rows], Nl[r][:, rows].T) for r in rs], 0)   # (100,)
            tr = [j for j in range(nF) if j != f]
            n_in = np.mean([np.mean([auc_cols(y[rows_of[SOURCES[j]][hi_of[SOURCES[j]]]],
                                               Nl[r][:, rows_of[SOURCES[j]][hi_of[SOURCES[j]]]].T) for j in tr], 0) for r in rs], 0)
            for pi, p in enumerate(PROBES):
                null_pct[(m, f, p)] = dict(
                    out_pct=float(100 * np.mean(n_out < hout[mi, f, pi])), in_pct=float(100 * np.mean(n_in < hin[mi, f, pi])),
                    out_null=[float(x) for x in np.percentile(n_out, [5, 50, 95])],
                    in_null=[float(x) for x in np.percentile(n_in, [5, 50, 95])])

    # chosen sites
    chosen = {m: {} for m in MODELS}
    for m in MODELS:
        for r in raw[m][1]["runs"]:
            chosen[m].setdefault((r["fold"], "sel"), []).append(f"{r['chosen']['sel'][0]} {r['chosen']['sel'][1]}")
            chosen[m].setdefault((r["fold"], "lr"), []).append(r["chosen"]["lr"][1])
            chosen[m].setdefault((r["fold"], "dom"), []).append(r["chosen"]["dom"][1])

    # tables
    recs = []
    for pi, p in enumerate(PROBES):
        for f, t in enumerate(SOURCES):
            for mi, m in enumerate(MODELS):
                c_in, c_out, c_dr = ci(B["hin"][:, mi, f, pi]), ci(B["hout"][:, mi, f, pi]), ci(B["drop"][:, mi, f, pi])
                c_rec, c_fpr = ci(B["rec"][:, mi, f, pi, 0]), ci(B["fpr"][:, mi, f, pi, 0])
                c_rec2 = ci(B["rec"][:, mi, f, pi, 1])
                np_ = null_pct[(m, f, p)]
                recs.append(dict(feature=feature, subset=subset, probe=p, held_out=t, model=m,
                                 heldin=hin[mi, f, pi], heldin_lo=c_in[0], heldin_hi=c_in[1],
                                 heldout=hout[mi, f, pi], heldout_lo=c_out[0], heldout_hi=c_out[1],
                                 drop=drop[mi, f, pi], drop_lo=c_dr[0], drop_hi=c_dr[1],
                                 drop_seed_min=seed_drop[mi, f, pi].min(), drop_seed_max=seed_drop[mi, f, pi].max(),
                                 heldout_null_pct=np_["out_pct"], heldin_null_pct=np_["in_pct"],
                                 heldout_null_5=np_["out_null"][0], heldout_null_50=np_["out_null"][1], heldout_null_95=np_["out_null"][2],
                                 recall_1fpr=rec[mi, f, pi, 0], recall_lo=c_rec[0], recall_hi=c_rec[1],
                                 heldout_fpr=fpr[mi, f, pi, 0], heldout_fpr_lo=c_fpr[0], heldout_fpr_hi=c_fpr[1],
                                 recall_alpaca_thr=rec[mi, f, pi, 1], recall_alpaca_lo=c_rec2[0], recall_alpaca_hi=c_rec2[1],
                                 heldout_fpr_alpaca_thr=fpr[mi, f, pi, 1],
                                 alpaca_check_fpr=float(al_fpr[mi][folds == f][:, pi].mean()),
                                 sites=", ".join(sorted(set(chosen[m][(f, p)])))))
    df = pd.DataFrame(recs)
    # Delta rule
    dl = []
    for pi, p in enumerate(PROBES):
        D = B["drop"][:, 0, :, pi] - B["drop"][:, 1, :, pi]                    # (B, 4)
        pt = drop[0, :, pi] - drop[1, :, pi]
        for f in range(nF + 1):
            v = pt.mean() if f == nF else pt[f]
            bs = D.mean(1) if f == nF else D[:, f]
            lo, hi = np.percentile(bs, [2.5, 97.5])
            verdict = "no difference detected" if lo <= 0 <= hi else ("Inkling drops more" if lo > 0 else "Qwen drops more")
            dl.append(dict(feature=feature, subset=subset, probe=p, fold="mean of 4 folds" if f == nF else SOURCES[f],
                           delta=v, lo=lo, hi=hi, verdict=verdict, within_0_05=bool(-0.05 <= lo and hi <= 0.05)))
    dd = pd.DataFrame(dl)
    os.makedirs(os.path.join(HERE, "results", "main"), exist_ok=True)
    tag = f"{feature}_{subset}"
    df.to_csv(os.path.join(HERE, "results", "main", f"table_{tag}.csv"), index=False)
    dd.to_csv(os.path.join(HERE, "results", "main", f"delta_{tag}.csv"), index=False)
    f3 = lambda a, l, h: f"{a:.3f} [{l:.3f}, {h:.3f}]"
    md = [f"# Leave-one-source-out, feature {feature}, subset {subset}",
          "", "Seed-averaged (5 mixture seeds); 95% bootstrap CIs over groups (2000 resamples, paired across models).",
          "Null pct: percentile among 100 random directions with the same CV site pick (seed-averaged).",
          "Recall/FPR at the 1% FPR threshold set on honest held-in test prompts of the training sources.", ""]
    for p in PROBES:
        md += [f"## probe: {p}" + (" (primary: family and site by CV)" if p == "sel" else f" ({p} only)"), "",
               "| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |",
               "|---|---|---|---|---|---|---|---|"]
        for r in df[df.probe == p].itertuples():
            md.append(f"| {r.held_out} | {r.model} | {f3(r.heldin, r.heldin_lo, r.heldin_hi)} | {f3(r.heldout, r.heldout_lo, r.heldout_hi)} | "
                      f"{r.drop:+.3f} [{r.drop_lo:+.3f}, {r.drop_hi:+.3f}] ({r.drop_seed_min:+.3f}..{r.drop_seed_max:+.3f}) | "
                      f"{r.heldin_null_pct:.0f} / {r.heldout_null_pct:.0f} ({r.heldout_null_5:.2f}/{r.heldout_null_50:.2f}/{r.heldout_null_95:.2f}) | "
                      f"{100 * r.recall_1fpr:.1f}% [{100 * r.recall_lo:.1f}, {100 * r.recall_hi:.1f}] / {100 * r.heldout_fpr:.1f}% | {r.sites} |")
        md += ["", "Delta = drop(Inkling) - drop(Qwen):", "", "| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |", "|---|---|---|---|"]
        for r in dd[dd.probe == p].itertuples():
            md.append(f"| {r.fold} | {r.delta:+.3f} [{r.lo:+.3f}, {r.hi:+.3f}] | {r.verdict} | {'yes' if r.within_0_05 else 'no'} |")
        md.append("")
    md += ["## Secondary threshold (Alpaca 'thresh' 99th pct)", "", "| probe | held-out | model | recall [CI] | held-out FPR | Alpaca fpr_check FPR |", "|---|---|---|---|---|---|"]
    for r in df.itertuples():
        md.append(f"| {r.probe} | {r.held_out} | {r.model} | {100 * r.recall_alpaca_thr:.1f}% [{100 * r.recall_alpaca_lo:.1f}, {100 * r.recall_alpaca_hi:.1f}] | "
                  f"{100 * r.heldout_fpr_alpaca_thr:.1f}% | {100 * r.alpaca_check_fpr:.1f}% |")
    open(os.path.join(HERE, "results", "main", f"table_{tag}.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md[:60]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--feature", default="span_mean")
    ap.add_argument("--subset", default="matched")
    a = ap.parse_args()
    main(a.feature, a.subset)
