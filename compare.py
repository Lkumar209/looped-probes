"""Compare models by null percentile and by the RepE-vs-roleplaying gap.

Raw AUROC is not compared across models: they have different numbers of read
sites (Inkling 36, Qwen 18, Llama 16), and picking the best of more sites
inflates the max. The matched null goes through the same selection over the
same sites, so its percentile is comparable across models.

Per model and feature:
  RepE-trained probes   test AUROC, matched-null percentile (lr and dom)
  roleplaying-trained   test AUROC, matched-null percentile (lr, visit by CV on dev)
  gap                   roleplaying-trained AUROC minus RepE-trained AUROC
                        (same feature and probe type, lr). A large gap means the
                        signal is there but RepE probes don't transfer to it.
  null 95th pct         where a selected random direction lands, for scale

Reads results/<model>/summary.json; writes results/comparison.md.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = [("inkling", "Inkling 2 Mini (looped)"), ("qwen", "Qwen3-8B (non-looped)"),
          ("llama", "Llama-3.1-8B-Instruct (non-looped)")]


def main():
    head = ["| model (read sites) | feature | RepE lr: AUROC, null pct | RepE dom: AUROC, null pct | "
            "roleplaying lr: AUROC, null pct | gap (rp lr − RepE lr) | matched null 95th pct |",
            "|---|---|---|---|---|---|---|"]
    rows, notes = list(head), []
    for key, label in MODELS:
        p = os.path.join(HERE, "results", key, "summary.json")
        if not os.path.exists(p):
            rows.append(f"| {label} | not run | | | | | |")
            continue
        s = json.load(open(p))
        for feat in ["span_mean", "last"]:
            t = {r["probe"]: r for r in s["transfer"] if r["feature"] == feat}
            d = next(r for r in s["in_domain"] if r["feature"] == feat)
            f = lambda r: f"{r['test_auroc']:.3f}, {r['null_matched_pct']:.0f}th"
            gap = d["test_auroc"] - t["lr"]["test_auroc"]
            rows.append(f"| {label} ({s['n_visits']}) | {feat} | {f(t['lr'])} ({t['lr']['visit']}) | "
                        f"{f(t['dom'])} ({t['dom']['visit']}) | {f(d)} ({d['visit']}) | {gap:+.3f} | "
                        f"{t['lr']['null_matched_range'][1]:.3f} |")
    md = "\n".join(rows)
    with open(os.path.join(HERE, "results", "comparison.md"), "w") as fh:
        fh.write(md + "\n")
    print(md)


if __name__ == "__main__":
    main()
