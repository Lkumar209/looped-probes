# FACTS: numbers for the post, each with its source and caveat

For Laxya to write from and check against. Each entry gives the claim, the number with its 95%
interval, the source file, and the caveat. "Pending" means the run is not finished; do not write
it yet. Last updated: Dec 6, 2026.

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

## F5. Pass analyses, Inkling only (main looping evidence; exploratory)
Source: `results/passes_mix/` (`pass_analysis.py`, seed 0, mixture lr).
- Held-in decodability: every source is decodable at every pass (100th percentile). Mean over layers
  and sources is 0.940 / 0.972 / 0.965 for passes 1 / 2 / 3. Paired CIs are pending (`pass_ci.py`).
- Held-out transfer by pass (mean over layers): insider trading 0.787 / 0.727 / 0.538; sandbagging
  0.709 / 0.552 / 0.622; RepE 0.550 / 0.487 / 0.474; roleplaying 0.494 / 0.557 / 0.542. Paired CIs
  are pending.
- Cross-pass transfer (figure `cross_pass_matrix_span_mean.png`):
  - Moving the probe one pass at the same layer costs 0.072 held-in AUROC, and two passes cost 0.093.
  - Within a pass, moving 1 / 3 / 6 layers costs 0.021 / 0.066 / 0.130.
- The outlier coordinate removed, RMS norm, or both: every number above changes by 0.01 or less.
  Pass-centering is a constant score shift, so it cannot change AUROC; it matters only for thresholds.
- Similarity:
  - Cosine between passes at the same layer is 0.88 to 0.97 (pass 1 vs 2) and 0.93 to 0.98 (pass 2 vs 3).
  - At L17, pass 1 vs pass 3 is −0.15, the coordinate-2027 flip.
  - Linear CKA is 0.93 to 0.97 throughout.
- Pass-aware probe: pending.
- Caveat: pass 1 is not an unlooped model. These weights were trained to run 3 passes.

## F6. Toy models (workstream 4)
Every toy result is about sub-million-parameter models on a synthetic task with no deception. They
illustrate mechanisms and do not measure Inkling.
- Setting and choice: `results/toy/SETTINGS.md`.
- First result, plain task, looped (2-layer core × 4), seed 0. Source:
  `toy/results/probe_plain_looped_s0.json`.
  - Task accuracy is 1.00 at 2 to 8 hops.
  - The answer (8 hops) is linearly decodable at the query token from pass 3: 0.56 after pass 3's first
    block, 0.96 after pass 3, 1.00 in pass 4.
  - The random-init control decodes the answer at 0.34, not at the 0.06 chance level, so the bar is
    0.34.
  - Norms grow every pass (9.8 → 26.6).
- Flag task, deep vs looped vs equal-parameter small, 3 seeds: pending.
