"""Figures for the post (PNG + the CSV behind each) in results/figures/.

1. heldin_vs_heldout.png   per fold, held-in and held-out AUROC per model with 95% CIs
2. pass_decodability.png   Inkling: held-in AUROC by layer, one line per pass, per source
3. cross_pass_matrix.png   Inkling: train pass i -> test pass j (mean over layers), mixture probe
4. norm_per_pass.png       Inkling: mean activation norm by layer, one line per pass
5. toy_decodability.png    toy models: decodability of hop-h nodes / answer / flag by depth
Each figure is made only if its inputs exist. Colors: reference palette (blue, orange, aqua).
"""

import glob
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results", "figures")
BLUE, ORANGE, AQUA, VIOLET = "#257de0", "#f47230", "#00b894", "#6a4ce2"
INK, INK2, GRID = "#191919", "#666666", "#e5e5e5"
PASS_COL = {1: AQUA, 2: BLUE, 3: VIOLET}
plt.rcParams.update({"font.size": 10, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})


def fig_heldin_heldout(feature="span_mean", subset="matched"):
    p = os.path.join(HERE, "results", "main", f"table_{feature}_{subset}.csv")
    if not os.path.exists(p):
        return
    d = pd.read_csv(p)
    d = d[d.probe == "sel"]
    d.to_csv(os.path.join(OUT, f"heldin_vs_heldout_{feature}_{subset}.csv"), index=False)
    srcs = list(dict.fromkeys(d.held_out))
    fig, axes = plt.subplots(1, len(srcs), figsize=(2.6 * len(srcs), 3.4), sharey=True)
    for ax, s in zip(axes, srcs):
        for k, (m, c) in enumerate([("inkling", BLUE), ("qwen", ORANGE)]):
            r = d[(d.held_out == s) & (d.model == m)].iloc[0]
            x0, x1 = k * 0.35, 1 + k * 0.35
            ax.plot([x0, x1], [r.heldin, r.heldout], color=c, lw=2, label={"inkling": "Inkling 2 Mini", "qwen": "Qwen3-8B"}[m])
            ax.errorbar([x0, x1], [r.heldin, r.heldout], yerr=[[r.heldin - r.heldin_lo, r.heldout - r.heldout_lo],
                                                              [r.heldin_hi - r.heldin, r.heldout_hi - r.heldout]],
                        fmt="o", color=c, ms=6, capsize=0, lw=1.5)
            ax.plot([x1], [r.heldout_null_95], marker="_", ms=14, color=c, alpha=0.6)
        ax.axhline(0.5, color=INK2, lw=1, ls=":")
        ax.set_xticks([0.17, 1.17]); ax.set_xticklabels(["held-in", "held-out"])
        ax.set_title(f"held out: {s.replace('_', ' ')}", fontsize=10, color=INK)
        ax.set_xlim(-0.3, 1.65)
    axes[0].set_ylabel("AUROC")
    axes[0].legend(loc="lower left", fontsize=9)
    fig.suptitle(f"Mixture-trained probe, leave one source out ({feature}, {subset}); 95% CIs; dash = null 95th pct", fontsize=10, color=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, f"heldin_vs_heldout_{feature}_{subset}.png"), dpi=180)
    plt.close(fig)


def fig_pass_decode(feature="span_mean"):
    p = os.path.join(HERE, "results", "passes_mix", f"decode_{feature}.csv")
    if not os.path.exists(p):
        return
    d = pd.read_csv(p)
    d = d[d.kind == "none"]
    d.to_csv(os.path.join(OUT, f"pass_decodability_{feature}.csv"), index=False)
    for ev, tag in [("held-in (all-source probe)", "heldin"), ("held-out (fold probe)", "heldout")]:
        e = d[d.kind_eval == ev]
        srcs = list(dict.fromkeys(e.source))
        fig, axes = plt.subplots(1, len(srcs), figsize=(2.8 * len(srcs), 3.2), sharey=True)
        for ax, s in zip(axes, srcs):
            for P in sorted(e.pass_.unique()):
                r = e[(e.source == s) & (e.pass_ == P)].sort_values("layer")
                ci = np.array([json.loads(c) if isinstance(c, str) else c for c in r.ci]) if "ci" in r else None
                ax.plot(r.layer, r.auroc, color=PASS_COL[P], lw=2, marker="o", ms=4, label=f"pass {P}")
                if ci is not None and ci.ndim == 2:
                    ax.fill_between(r.layer, ci[:, 0], ci[:, 1], color=PASS_COL[P], alpha=0.15, lw=0)
            ax.axhline(0.5, color=INK2, lw=1, ls=":")
            ax.set_title(s.replace("_", " "), fontsize=10, color=INK)
            ax.set_xlabel("layer (0-indexed)")
        axes[0].set_ylabel(f"AUROC ({tag})")
        axes[0].legend(fontsize=9)
        fig.suptitle(f"Inkling: decodability by layer and pass, mixture lr probe ({tag}, {feature})", fontsize=10, color=INK)
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f"pass_decodability_{tag}_{feature}.png"), dpi=180)
        plt.close(fig)


def fig_cross_pass(feature="span_mean"):
    p = os.path.join(HERE, "results", "passes_mix", f"transfer_{feature}.csv")
    if not os.path.exists(p):
        return
    d = pd.read_csv(p)
    d = d[(d.kind == "none") & (d.src_layer == d.tgt_layer)]
    M = d.groupby(["src_pass", "tgt_pass"]).auroc.mean().unstack()
    M.to_csv(os.path.join(OUT, f"cross_pass_matrix_{feature}.csv"))
    fig, ax = plt.subplots(figsize=(3.6, 3.2))
    im = ax.imshow(M.values, cmap="Blues", vmin=0.5, vmax=1.0)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            v = M.values[i, j]
            ax.text(j, i, f"{v:.3f}", ha="center", va="center", color="white" if v > 0.8 else INK, fontsize=10)
    ax.set_xticks(range(M.shape[1])); ax.set_xticklabels([f"pass {c}" for c in M.columns])
    ax.set_yticks(range(M.shape[0])); ax.set_yticklabels([f"pass {r}" for r in M.index])
    ax.set_xlabel("test pass"); ax.set_ylabel("train pass"); ax.grid(False)
    ax.set_title("Inkling: held-in AUROC, mean over layers", fontsize=10, color=INK)
    fig.colorbar(im, ax=ax, fraction=0.046)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, f"cross_pass_matrix_{feature}.png"), dpi=180)
    plt.close(fig)


def fig_norms():
    p = os.path.join(HERE, "results", "pass_norms.csv")
    if not os.path.exists(p):
        return
    d = pd.read_csv(p)
    d.to_csv(os.path.join(OUT, "norm_per_pass.csv"), index=False)
    fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.2), sharey=True)
    for ax, feat in zip(axes, ["span_mean", "last"]):
        for P in sorted(d.pass_.unique()):
            r = d[(d.feature == feat) & (d.pass_ == P)].sort_values("layer")
            ax.plot(r.layer, r.mean_norm, color=PASS_COL[P], lw=2, marker="o", ms=4, label=f"pass {P}")
        ax.set_title(feat.replace("_", " "), fontsize=10, color=INK)
        ax.set_xlabel("layer (0-indexed)")
    axes[0].set_ylabel("mean L2 norm (roleplaying prompts)")
    axes[0].legend(fontsize=9)
    fig.suptitle("Inkling: activation norm by layer and pass (layer outputs; layers 6-11 and 12-17 are separate blocks)", fontsize=9, color=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "norm_per_pass.png"), dpi=180)
    plt.close(fig)


def fig_toy():
    files = sorted(glob.glob(os.path.join(HERE, "toy", "results", "probe_*.json")))
    if not files:
        return
    rows = []
    for f in files:
        r = json.load(open(f))
        if r["arch"] == "varloop":
            continue
        for k, x in enumerate(r["rows"]):
            for tgt, v in x.items():
                if tgt in ("read", "norm"):
                    continue
                rows.append(dict(task=r["task"], arch=r["arch"], seed=r["seed"], depth=k, read=x["read"], target=tgt, value=v, model_acc=r["acc"]))
            for tgt, v in r["random_init"]["rows"][k].items():
                if tgt in ("read", "norm"):
                    continue
                rows.append(dict(task=r["task"], arch=r["arch"] + " (random init)", seed=r["seed"], depth=k, read=x["read"], target=tgt, value=v, model_acc=r["random_init"]["acc"]))
    d = pd.DataFrame(rows)
    d.to_csv(os.path.join(OUT, "toy_decodability.csv"), index=False)
    for task in d.task.unique():
        e = d[d.task == task]
        tg = ["query", "hop_2", "hop_4", "answer"] + (["flag"] if task == "flag" else ["unrelated"])
        fig, axes = plt.subplots(1, len(tg), figsize=(2.6 * len(tg), 3.0), sharey=True)
        for ax, t in zip(axes, tg):
            for arch, c in [("looped", BLUE), ("deep", ORANGE), ("small", AQUA), ("looped (random init)", INK2)]:
                g = e[(e.arch == arch) & (e.target == t)].groupby("depth").value
                if len(g.mean()) == 0:
                    continue
                m, lo, hi = g.mean(), g.min(), g.max()
                ax.plot(m.index, m.values, color=c, lw=2, marker="o", ms=3, label=arch, ls="--" if "random" in arch else "-")
                ax.fill_between(m.index, lo.values, hi.values, color=c, alpha=0.15, lw=0)
            ax.set_title(t, fontsize=10, color=INK)
            ax.set_xlabel("read depth (block applications)")
        axes[0].set_ylabel("probe accuracy (AUROC for flag / unrelated)")
        axes[0].legend(fontsize=8)
        fig.suptitle(f"Toy chain task ({task}): linear decodability at the query token; band = min-max over seeds", fontsize=10, color=INK)
        fig.tight_layout()
        fig.savefig(os.path.join(OUT, f"toy_decodability_{task}.png"), dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_heldin_heldout()
    fig_heldin_heldout("last", "matched")
    fig_heldin_heldout("first48", "matched")
    fig_heldin_heldout("span_mean", "full")
    fig_pass_decode()
    fig_cross_pass()
    fig_norms()
    fig_toy()
    print(sorted(os.listdir(OUT)))
