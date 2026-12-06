# Pre-registration: general probes, Inkling 2 Mini vs Qwen3-8B (written Dec 5, 2026)

Written and committed before any new run of this phase. Everything already in README.md
(Nov 27 to Dec 4) was run before this file and is not covered by it. Any change after the
commit is listed at the bottom with a date and a reason.

## 1. Question and headline quantity

Does a probe trained on a mixture of deception sources lose more when tested on a new source
in Inkling 2 Mini (looped) than in Qwen3-8B (not looped)?

- Sources (4): RepE instructed pairs, roleplaying, sandbagging, insider trading.
- Folds: leave one source out. Train on the other 3, test on the held-out one. All 4 folds are run.
- **Held-in AUROC** for a fold: the mean, over the 3 training sources, of the AUROC on each
  source's held-in test split (AUROC per source, then averaged; scores are not pooled across sources).
- **Held-out AUROC**: AUROC on all primary prompts of the held-out source.
- **Drop** = held-in AUROC minus held-out AUROC, per model, per fold.
- Each model's drop is averaged over the 5 mixture seeds (section 3) before anything else.
- Headline: drop per model per fold, and the mean of the 4 fold drops per model. Absolute
  held-in and held-out AUROCs are always shown next to the drop.

## 2. Decision rule ("almost the same" vs "different")

- Quantity: Δ = drop(Inkling) minus drop(Qwen), per fold and for the mean over folds.
- If the 95% bootstrap interval of Δ contains 0, we report "no difference detected" (not
  "the same"). If it excludes 0, we report a difference, with its sign and size.
- Exploratory, labeled as such: whether the whole interval lies inside [-0.05, +0.05]
  ("within 0.05 AUROC").
- 4 folds plus 1 mean = 5 intervals, with no multiple-comparison correction. This is stated
  next to every result.
- Whatever the outcome: Inkling and Qwen differ in architecture (MoE vs dense), size, training
  data and tokenizer. A difference in drop is a model difference, not evidence about looping.

**Bootstrap procedure.**
- 2000 resamples, seed 0.
- In each resample, for every source separately, draw groups with replacement from that
  source's evaluation set. A group is a scenario for roleplaying, a fact for RepE, and a single
  prompt for sandbagging and insider trading (one prompt per transcript).
- The same resampled groups are used for both models and all 5 seeds, so Δ is paired.
- Probes, thresholds and selected sites are held fixed (no refitting inside the bootstrap).
  So the interval covers test-set sampling only. Training variance shows up in the seed spread,
  which is reported separately (min and max over seeds).
- In each resample: per seed and model, compute the held-in and held-out AUROCs, then the drop;
  average over seeds; take Δ. The 2.5th and 97.5th percentiles form the interval. A resample
  where a source has only one class is redrawn.

## 3. Data, splits, training mixture

- Prompt ids, labels, texts and spans are the same as in the earlier runs (`data/prompts*/`).
  Both models use exactly the same ids. The 6 sandbagging prompts missing on Inkling earlier
  are excluded for both.
- **Primary subsets:** length-matched subsets for sandbagging (170/170) and insider trading
  (217/217), from `results/length/matched_ids.json` (seed 0). Full RepE (550) and full
  roleplaying (737) are primary; their span-length AUROC was about 0.5.
- **Secondary:** the same analysis on the full sandbagging (926) and insider-trading (672) sets.
- **Held-in split:** for each source, 70% of groups go to a training pool and 30% to the held-in
  test split. Random by group, seed 0, fixed for all seeds and both models. When a source is held
  out, all its primary prompts are the held-out test set.
- **Mixture:** for each training source, draw up to 120 honest and 120 deceptive prompts from its
  training pool (cap 240 per source, balanced by label within the source). If the pool has fewer,
  the class count is set by the smaller class. The 5 mixture seeds (0 to 4) change only which
  prompts are drawn.

## 4. Probes, features, sites, selection

- **Read sites:** Inkling 36 (layers 6 to 17 × passes 1 to 3); Qwen 18 (layers 9 to 26).
- **Features:**
  - Span mean (Apollo rule, leaving out the last 5 words) is **primary**.
  - Last token is secondary.
  - First-48-token span mean is an exploratory check on stated-intent wording. It uses the
    first min(48, span) span tokens; RepE spans are all at or under 30 tokens, so for RepE it
    equals the span mean.
- **Probe families:** logistic regression (standardized, C = 0.1) and difference of means
  (standardized).
- **Primary probe:** probe family and site (layer and pass) are chosen jointly by grouped 5-fold
  CV inside the training mixture.
  - Groups are source:group, and folds are by GroupKFold.
  - The CV score is the mean over folds of the mean per-source AUROC in the validation fold.
  - The held-out source is never used for selection, and the held-in test split is not used either.
  - The chosen probe is then refit on the whole mixture.
- **Secondary:** the same selection restricted to lr only and to dom only.
- **Matched null, every cell:**
  - 100 random unit directions per site, in the mixture's standardized space.
  - Each draw picks its site by the same CV score as the probe. For an untrained direction this
    is the mean per-source validation AUROC over the same folds.
  - Each draw is then scored exactly like the probe.
  - We report the percentile of the probe's held-in and held-out AUROCs among the 100 null draws,
    and the null's 5th, 50th and 95th percentiles.
  - The null does not mimic the lr-vs-dom choice; it is one direction per site.

## 5. Metrics

- AUROC, with the bootstrap of section 2. Single-model intervals use the same resamples.
- **Recall at 1% FPR, primary threshold:** the 99th percentile of the probe's scores on the honest
  prompts of the held-in test splits, pooled over the 3 training sources. We report recall and
  the realized FPR on the held-out source.
- **Secondary threshold:** the 99th percentile on Alpaca 'thresh' (971 honest). We report recall
  on the held-out source and FPR on Alpaca 'fpr_check' (485).

## 6. Weak baseline kept for reference

The earlier RepE-only probes (train RepE, sites picked on roleplaying dev) stay in the README as a
clearly labeled weak baseline. They are not part of the decision rule.

## 7. Inkling-only pass analyses (main looping evidence, workstream 3)

These use the primary mixture-trained setup (span mean; last token secondary). They are
descriptive, with bootstrap intervals and matched nulls where a probe is scored:

- probe quality by layer and pass;
- cross-pass transfer matrix compared with layer-to-layer drop;
- cosine, linear CKA and norms per pass;
- the pass-aware probe (concatenating 3 passes) against the best single pass, and against 3 Qwen
  layers;
- the outlier-coordinate / RMS / pass-indicator controls.

Pass 1 is treated as an approximate within-model "unlooped" reference, not a clean control (its
weights were trained for 3 passes). No pass result is called a looping effect unless it is a
within-Inkling comparison, and even then it is about these weights.

## 8. Analyses labeled exploratory

- The ±0.05 equivalence reading in section 2.
- The first-48-token feature.
- Anything on the full (non-length-matched) sandbagging and insider sets.
- The Alpaca threshold.
- The lr-only and dom-only rows.
- The Goodfire reward-hack source, if added; it would be a 5th source and a new set of folds.
- All workstream 3 pass analyses (descriptive, many comparisons).
- All toy-model results (workstream 4). These are about small models on a synthetic task with
  no deception. They illustrate mechanisms and do not measure Inkling.
- Any analysis not listed in sections 1 to 5.

## Changes after commit
- Dec 6 (implementation detail, decided while writing the code, before any result): inside the CV,
  features are standardized with the whole mixture's mean and sd (label-free) rather than per CV fold.
  lr is fit exactly through the Gram matrix (same objective as sklearn; `fastlr.py` check).
- Dec 6: held-in split groups are drawn on the full source (seed 0); the length-matched subsets
  inherit that assignment.
- Dec 6: first-48 for roleplaying used new NDIF extractions for spans longer than 48 tokens (441
  Inkling / 394 Qwen prompts); shorter spans use the existing span mean.
