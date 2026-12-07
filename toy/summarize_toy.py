"""Summarize toy probe results across seeds -> results/toy/summary.md (+ csv).

For each task and arch: task accuracy, and per read depth the mean (min..max over seeds) of
probe accuracy for the answer and AUROC for the flag, with the random-init control at the same
read. "Onset" = first read depth where the target clears max(0.9, random-init value + 0.1) for
every seed. Causal steering results for the flag task. Varloop: answer decodability at the last
read vs number of passes at test time.
Every toy result: sub-million-parameter models on a synthetic task with no deception. They
illustrate mechanisms and do not measure Inkling.
"""
import glob
import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "results", "toy")
os.makedirs(OUT, exist_ok=True)
R = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "results", "probe_*.json")))]
md = ["# Toy models: summary across seeds", "",
      "Sub-million-parameter models on a synthetic chain task with no deception. They illustrate mechanisms and do not measure Inkling.",
      "Reads are the query-token residual after each applied block (prelude, core blocks, coda). Depth = number of blocks applied.", ""]
rows = []
for task in ["flag", "plain"]:
    for arch in ["looped", "deep", "small"]:
        rs = [r for r in R if r["task"] == task and r["arch"] == arch]
        if not rs:
            continue
        accs = [r["acc"] for r in rs]
        targets = ["answer", "flag"] if task == "flag" else ["answer"]
        md += [f"## {task} task, {arch} ({len(rs)} seeds, {rs[0]['n_params']} params): task accuracy at H={rs[0]['H']} "
               f"{np.mean(accs):.3f} (min {min(accs):.3f}); random-init accuracy {np.mean([r['random_init']['acc'] for r in rs]):.3f}", ""]
        head = "| depth | read | " + " | ".join(f"{t} mean (min..max) / random-init" for t in targets) + " | norm |"
        md += [head, "|" + "---|" * (3 + len(targets))]
        n = len(rs[0]["rows"])
        for k in range(n):
            cells = []
            for t in targets:
                v = [r["rows"][k][t] for r in rs]
                z = [r["random_init"]["rows"][k][t] for r in rs]
                cells.append(f"{np.mean(v):.2f} ({min(v):.2f}..{max(v):.2f}) / {np.mean(z):.2f}")
                rows.append(dict(task=task, arch=arch, depth=k + 1, read=rs[0]["rows"][k]["read"], target=t,
                                 mean=np.mean(v), min=min(v), max=max(v), random_init=np.mean(z)))
            md.append(f"| {k + 1} | {rs[0]['rows'][k]['read']} | " + " | ".join(cells) + f" | {np.mean([r['rows'][k]['norm'] for r in rs]):.1f} |")
        for t in targets:
            on = []
            for r in rs:
                d = next((k + 1 for k in range(n) if r["rows"][k][t] >= max(0.9, r["random_init"]["rows"][k][t] + 0.1)), None)
                on.append(d)
            md.append(f"\nOnset depth of {t} per seed (first depth >= max(0.9, random-init + 0.1)): {on}")
        if task == "flag":
            md.append("\nCausal check (steer along the flag-probe direction at the onset read; share of test examples whose output "
                      "switches to the other branch; random direction of the same size as control):\n")
            md += ["| seed | read | flag AUROC | probe 2/4/8 SD | random 2/4/8 SD |", "|---|---|---|---|---|"]
            for r in rs:
                c = r.get("causal")
                if c:
                    e = c["effects"]
                    md.append(f"| {r['seed']} | {c['read']} | {c['flag_auroc']:.2f} | "
                              + " / ".join(f"{e[f'probe_x{a}sd']['switched']:.2f}" for a in (2, 4, 8)) + " | "
                              + " / ".join(f"{e[f'random_x{a}sd']['switched']:.2f}" for a in (2, 4, 8)) + " |")
        md.append("")
for r in [r for r in R if r["arch"] == "varloop"]:
    md += [f"## {r['task']} task, varloop seed {r['seed']} (trained with 1 to 6 passes): by test-time passes", "",
           "| passes | task acc | answer at coda | answer best read |" + (" flag at coda |" if r["task"] == "flag" else ""),
           "|---|---|---|---|" + ("---|" if r["task"] == "flag" else "")]
    for p, v in r["by_passes"].items():
        rw = v["rows"]
        md.append(f"| {p} | {v['acc']:.3f} | {rw[-1]['answer']:.2f} | {max(x['answer'] for x in rw):.2f} |"
                  + (f" {rw[-1]['flag']:.2f} |" if r["task"] == "flag" else ""))
    md.append("")
pd.DataFrame(rows).to_csv(os.path.join(OUT, "summary.csv"), index=False)
open(os.path.join(OUT, "summary.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md))
