"""Spread of every length-controlled result over 5 matching seeds (0..4).
Reads results/length/control{,_seed1..4}.json (length_control.py <seed>), matched_ids{,_seed*}.json.
Only rows that depend on the matching ("matched" and "first48_matched") vary with the seed; the
null draw is the same (rng seed 0) in every run, so the spread is from the matching alone.
Output: results/length/seeds.md, seeds.csv
"""
import json, os
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
L = os.path.join(HERE, "results", "length")
rows, ns = [], []
for s in range(5):
    sfx = "" if s == 0 else f"_seed{s}"
    for r in json.load(open(os.path.join(L, f"control{sfx}.json"))):
        if "matched" in r["version"]:
            rows.append(dict(seed=s, model=r["model"], feature=r["feature"], probe=r["probe"], target=r["target"], version=r["version"],
                             auroc=r["test_auroc"], lo=r["ci"][0], hi=r["ci"][1], null_pct=r["null_pct"], null_95=r["null_95"]))
    m = json.load(open(os.path.join(L, f"matched_ids{sfx}.json")))
    for t, v in m.items():
        ns.append(dict(seed=s, target=t, bins=v["bins"], n=f"{v['n_after'][0]}/{v['n_after'][1]}", worst_dev=v["worst_case_dev"]))
d = pd.DataFrame(rows); d.to_csv(os.path.join(L, "seeds.csv"), index=False)
g = d.groupby(["model", "feature", "probe", "target", "version"])
s = g.agg(auroc_seed0=("auroc", lambda x: x.iloc[0]), auroc_min=("auroc", "min"), auroc_max=("auroc", "max"),
          ci_lo_min=("lo", "min"), ci_hi_max=("hi", "max"), pct_min=("null_pct", "min"), pct_max=("null_pct", "max"),
          above95=("null_pct", lambda x: int((x >= 95).sum()))).reset_index()
md = ["# Length matching over 5 seeds", "", "## Subsets", "", "| seed | target | bins | n (h/d) | worst-case length |AUROC-0.5| |", "|---|---|---|---|---|"]
md += [f"| {r['seed']} | {r['target']} | {r['bins']} | {r['n']} | {r['worst_dev']:.3f} |" for r in ns]
md += ["", "## Results (min..max over seeds)", "", "| model | feature | probe | target | version | AUROC seed 0 | AUROC min..max | widest CI | null pct min..max | seeds at >=95th |", "|---|---|---|---|---|---|---|---|---|---|"]
for r in s.itertuples():
    md.append(f"| {r.model} | {r.feature} | {r.probe} | {r.target} | {r.version} | {r.auroc_seed0:.3f} | {r.auroc_min:.3f}..{r.auroc_max:.3f} | "
              f"[{r.ci_lo_min:.3f}, {r.ci_hi_max:.3f}] | {r.pct_min:.0f}..{r.pct_max:.0f} | {r.above95}/5 |")
open(os.path.join(L, "seeds.md"), "w").write("\n".join(md) + "\n")
print("\n".join(md))
