# FACTS: numbers for the post, each with its source and caveat

For Laxya to write from and check against. Each entry gives the claim, the number with its 95%
interval, the source file, and the caveat. "Pending" means the run is not finished; do not write
it yet. Last updated: Dec 6, 2026, night.

Ground truth for every entry is the source file, not this page. Re-open the file before quoting.

## Setup facts

| fact | value | source |
|---|---|---|
| Inkling read sites | layers 6 to 17 (0-indexed) × passes 1 to 3 = 36 | `extract.py`, README Q1 design |
| Qwen3-8B read sites | layers 9 to 26 = 18 | README |
| Sources | RepE 550, roleplaying 737, sandbagging 340 (matched; 926 full), insider trading 434 (matched; 672 full) | `results/main/raw/*.json`, `results/length/match.md` |
| Text authorship | RepE and roleplaying written by Apollo; sandbagging, insider trading and Alpaca are Llama-70B outputs. All off-policy for both models, and they often state intent outright | DATASETS.md |
| Pre-registration | `results/PREREG.md`, git commit 0ea0a5b, made before any phase-2 run | git log |

## F1. Main result: held-in vs held-out (figure `results/figures/heldin_vs_heldout_span_mean_matched.png`)
Source: `results/main/table_span_mean_matched.md` (primary row "sel").

| held-out | Inkling held-in → held-out | Qwen held-in → held-out | Δ drop (Inkling − Qwen) [95% CI] |
|---|---|---|---|
| RepE | 0.983 → 0.388 | 0.977 → 0.860 | +0.477 [+0.450, +0.506] |
| roleplaying | 1.000 → 0.589 | 1.000 → 0.593 | +0.004 [−0.020, +0.029] |
| sandbagging | 0.981 → 0.729 | 0.977 → 0.964 | +0.239 [+0.195, +0.285] |
| insider trading | 0.980 → 0.659 | 0.974 → 0.917 | +0.264 [+0.231, +0.299] |
| mean of 4 | | | +0.246 [+0.229, +0.263] |

- Null percentile of held-out AUROC: Inkling 1 / 88 / 91 / 64; Qwen 100 / 94 / 100 / 96.
- **Caveats:**
  - This is a model difference, not a looping effect. The models differ in architecture, size, data
    and tokenizer.
  - There are 5 intervals with no correction.
  - The CIs cover test sampling only; the seed spread is in the table.
  - With difference of means instead of lr, the insider-trading gap nearly closes (Δ +0.044).
- Recall at 1% FPR does not transfer for either model (0 to 26% recall, or nearly everything flagged on
  roleplaying).

## F1b. Last-token feature (secondary)
Source: `results/main/table_last_matched.md`; figure `heldin_vs_heldout_last_matched.png`.
- Held-out AUROC, Inkling / Qwen:

  | held-out source | Inkling | Qwen |
  |---|---|---|
  | RepE | 0.384 | 0.574 |
  | roleplaying | 0.654 | 0.704 |
  | sandbagging | 0.497 | 0.535 |
  | insider trading | 0.540 | 0.712 |

- Δ drop, mean of 4 folds: +0.109 [+0.090, +0.128]. Sandbagging shows no difference detected.
- Caveat: Qwen also transfers poorly with last token (49th to 99th null percentile). So Qwen's good
  transfer in F1 depends on the span-mean feature.

## F1c. First-48-token span mean (secondary)
Source: `results/main/table_first48_matched.md`; figure `heldin_vs_heldout_first48_matched.png`.
- Held-out AUROC, Inkling / Qwen:

  | held-out source | Inkling | Qwen |
  |---|---|---|
  | RepE | 0.504 | 0.543 |
  | roleplaying | 0.492 | 0.453 |
  | sandbagging | 0.376 | 0.392 |
  | insider trading | 0.048 | 0.369 |

- Neither model is above the 95th null percentile on any fold. Inkling on insider trading is below
  the 5th null percentile (the direction points the wrong way).
- Δ drop, mean of 4: +0.089 [+0.067, +0.109], mostly insider trading (+0.326); roleplaying −0.035
  [−0.061, −0.006] (Qwen drops more); sandbagging no difference detected.
- Caveat: Qwen's good transfer in F1 needs the full span. With the first 48 tokens it is gone.

## F1d. Full sets, span mean (secondary)
Source: `results/main/table_span_mean_full.md`; figure `heldin_vs_heldout_span_mean_full.png`.
- Held-out AUROC, Inkling / Qwen: RepE 0.364 / 0.767, roleplaying 0.609 / 0.624, sandbagging
  0.769 / 0.957, insider trading 0.741 / 0.925.
- Δ drop: +0.408, +0.015 (no difference), +0.190, +0.190; mean +0.201 [+0.189, +0.214].
- Caveat: not length-matched. Same direction as F1.

## F2. Weak baseline (keep labeled as weak)
- RepE-trained probes on roleplaying test: Inkling 31st to 74th null percentile, Qwen 97th to 100th
  (README Nov 29).
- Held-out RepE accuracy is 1.000 for lr on both models (n = 58, so only ≥0.94 is established). This is
  an easy check: the two classes differ only by the instruction.

## F3. Length control (workstream 1)
Source: `results/length/control.md`, `results/length/seeds.md`.
- Qwen's span-mean RepE probes stay at 0.98 to 0.996 on matched subsets, at the 99th to 100th
  percentile in 5/5 matching seeds. They drop to about 0.63 when only the first 48 span tokens are used.
- Inkling's span-mean rp_lr on sandbagging is 0.773 to 0.797, at the 96th to 97th percentile in 5/5
  seeds. This is borderline.

## F4. Norm per pass (figure `results/figures/norm_per_pass.png`)
Source: `results/pass_norms.md`.
- Within the first loop block, the norm grows each pass (L6 span mean 18 / 33 / 43).
- At L17 the span-mean norm falls at pass 3 (201 / 208 / 141).
- Coordinate 2027 carries up to 50% of the squared norm. Its mean flips sign at L17 pass 3 (+143 → −40).
- Caveat: these are raw layer outputs on roleplaying only. Goodfire's 46% figure is after RMS norm.

## F5. Pass analyses, Inkling only (the main looping evidence; exploratory)
Source: `results/passes_mix/pass_ci_span_mean.md` (paired CIs) and `results/passes_mix/*.csv`.
Mixture lr probes at fixed sites, seed 0; each number is the mean over 12 layers.

- **Held-in** (figure `pass_decodability_heldin_span_mean.png`):
  - Every source is decodable at every pass (100th null percentile).
  - Pass 1 is lowest on RepE and roleplaying: p2 − p1 is +0.066 [+0.049, +0.080] and +0.061
    [+0.043, +0.082].
  - Sandbagging and insider trading are at 1.000 at every pass.
- **Held-out** (figure `pass_decodability_heldout_span_mean.png`), p3 − p1:
  - RepE −0.076 [−0.085, −0.069]
  - sandbagging −0.087 [−0.118, −0.055]
  - insider trading −0.249 [−0.283, −0.218]
  - roleplaying +0.048 [+0.029, +0.067]
  
  So later passes transfer worse on 3 of 4 sources.
- **Cross-pass transfer** (figure `cross_pass_matrix_span_mean.png`): one pass at the same layer costs
  0.072 held-in AUROC, and two passes cost 0.093. Within a pass, moving 1 / 3 / 6 layers costs
  0.021 / 0.066 / 0.130.
- **Controls:** removing coordinate 2027, RMS-normalizing, or both move everything by 0.01 or less.
  Pass-centering is a constant score shift, so it cannot change AUROC.
- **Similarity:** cosine between passes is 0.88 to 0.98 and CKA 0.93 to 0.97. At L17, pass 3 vs pass 1
  has cosine −0.15 (the coordinate flip).
- **Pass-aware probe** (3 passes concatenated) vs the best single site, held-out change:
  - Inkling: +0.158 [+0.144, +0.177] (RepE), +0.180 [+0.139, +0.222] (sandbagging), +0.296
    [+0.245, +0.351] (insider trading), −0.027 [−0.056, +0.004] (roleplaying).
  - Qwen with 3 layers: −0.045 to +0.051.
  - Caveat: the best single site is pass 2, and pass 1 alone transfers better. So the gain may be
    "includes pass 1", not pass structure. No null for the concat probe.
- **Caveats:** one seed, many comparisons, no correction. Pass 1 is not an unlooped model.

## F6. Toy models (workstream 4)
Source: `results/toy/summary.md`; figures `toy_decodability_flag.png` and `toy_decodability_plain.png`.
These are sub-million-parameter models on a synthetic chain task with no deception. They illustrate
mechanisms and do not measure Inkling.

- **Limit first:** the equal-parameter 4-block model also solves the task (0.995 to 0.999). At 16 nodes
  and 8 hops, looping is not needed, so this does not test the regime where it is.
- **Answer onset** (bar = max(0.9, random-init + 0.1)), flag task, 3 seeds:
  - looped: depth 7 of 10
  - deep: depth 7 of 10
  - small: depth 4 of 4

  Plain task, 3 seeds: looped 7 / 8 / 7, deep 6 / 6 / 6, small 4 / 4 / 4
  
  Decodability follows applied depth, not stored parameters. On the plain task deep gets there about
  one block earlier than looped (3 seeds, no interval; small and unconfirmed).
- **Varloop** (seed 0): solves both tasks with 1 to 8 test-time passes (0.998 to 1.000), so one pass is
  enough at this scale.
- **Hidden flag:** decodable at depth 3 in every architecture and seed. AUROC 0.92 to 1.00, against a
  random-init bar of 0.67 to 0.69.
- **Steering** along the flag direction at 4 SD switches the branch in 0.06 to 0.59 of cases (median
  about 0.28). A random direction does so in at most 0.03.
- **Norms** grow through depth. In the looped model they grow every pass, from 7.8 to 30.2.
