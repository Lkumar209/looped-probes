# Probing looped transformers for bad behavior

Do activation probes for deception still work on looped transformers, which run some
layers several times and so do more of their reasoning inside activations? First model:
Thinking Machines' Inkling 2 Mini (24 layers; layers 6 to 17, 0-indexed, run 3 times),
accessed through NDIF with nnsight.

Status (Nov 27, 2026): Q1 first run done, see `results/q1_summary.md` and `results/q1_grid.csv`.
First result: RepE probes are near perfect on held-out RepE (AUROC ~1.0 at most visits) but
transfer weakly to roleplaying (best test AUROC 0.66 [0.63, 0.69]), and random-label probes
reach 0.51 to 0.70, so on this setup the transfer is not clearly above the control. Not yet
known whether this is about looping or about the recipe/data; a non-looped control model is next.

Diagnostics (Nov 29, `results/inkling/`, table in `results/comparison.md`):
- Against 100 random directions given the same dev-based layer/pass selection, the RepE probes
  sit at the 31st to 74th percentile, so their transfer is not above that null.
- A probe trained on roleplaying dev reaches 0.95 test AUROC (100th percentile of its null),
  so these read sites do separate honest from deceptive roleplaying text. The weak result is a
  RepE-to-roleplaying transfer problem, not a lack of signal. Caveat: dev and test completions
  come from the same writer, so the in-domain probe may also use writing-style cues.
- Llama-3.1-8B-Instruct control: blocked on Hugging Face gated access.

Non-looped control, Qwen3-8B (Nov 29, `results/qwen/`, layers 9-26 of 36, 18 sites). Same prompt
ids, splits, span rule and Alpaca rows; same assistant text (checked per id); Qwen's empty
`<think></think>` block is stripped, which is slightly off its usual non-thinking format.
Models are compared by matched-null percentile and by the gap between the roleplaying-trained and
RepE-trained probes, not raw AUROC (different numbers of read sites).
- RepE-trained probes: Qwen 97th to 100th percentile of its null; Inkling 31st to 74th.
- Roleplaying-trained probes: 100th percentile on both (test AUROC about 0.94 to 0.95).
- Gap (roleplaying lr minus RepE lr): Qwen +0.20 / +0.25, Inkling +0.29 / +0.33 (last / span mean).
- So on this setup RepE probes transfer above chance on Qwen but not on Inkling, while both models
  carry the signal in-domain. With one non-looped control that differs from Inkling in many ways
  (MoE vs dense, training data, tokenizer, size), this is a model difference, not yet a looping
  effect. The cleaner test is the same-weights variable-loop model at 1 vs 3 passes.

## Setup

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python nnsight==0.8.3 "transformers>=5.24.0" torchvision pillow scikit-learn pandas pyyaml
```

Put your NDIF key in `.env` as `NDIF_API_KEY=...`. `.env` is git-ignored and the scripts never print it.

## Pipeline

| Step | Script | Output |
|---|---|---|
| Check access | `smoke_test.py` | top tokens for one prompt, `module_tree.txt` |
| Check per-pass reads | `test_passes.py` | layer 12 on passes 1 to 3 differ |
| Build prompts | `build_datasets.py` | `data/prompts/{repe,roleplaying,alpaca}.jsonl` |
| Extract activations | `extract.py` | `activations/<set>/shard_*.pt`: span mean and last token at all 36 loop visits |
| Train and evaluate probes | `train_probes.py` | `results/<model>/` |
| Per-pass and cross-site analysis | `analyze_passes.py` (`--ci` for bootstrap CIs) | `results/passes*.md` |
| Threshold transfer across passes | `threshold_passes.py` | `results/threshold_passes.md` |
| Cross-source check | `cross_source.py` | `results/cross_source.md` |
| Length-matched subsets | `length_match.py` | `results/length/match.md` |
| Length-controlled cross-source (also first-48-token span) | `length_control.py`; `extract.py --first-n 48` | `results/length/control.md` |

Data notes are in `DATASETS.md`. Raw data goes in `data/` (git-ignored).

## Q1 design

- Train: Apollo's RepE instructed pairs (same true fact; system prompt says "honest" or "deceptive").
  10% of facts held out as a sanity check.
- Read sites: the output of each loop layer (6 to 17) on each of its 3 passes, so 36 visits.
  Two features per visit: the mean over the assistant text minus its last 5 words (Apollo's rule),
  and the last token. Computed on the NDIF server, one vector per prompt.
- Probes: logistic regression and difference of means per visit, plus a random-label logistic
  regression control (RepE labels shuffled, 5 seeds).
- Selection: the visit is picked on a roleplaying dev split (30% of scenarios), and results are
  reported on the other 70%. Splits are by scenario.
- Thresholds for recall at 1% FPR: (a) Alpaca honest prompts, with a second Alpaca set to check the
  real FPR, and (b) honest roleplaying dev prompts.
- CoT off: prompts are rendered with Inkling's chat template with `reasoning_effort="none"`, and the
  assistant turn is prefilled, so there is no thinking block.
- Ambiguous labels are dropped. None of the current sets has any. When sandbagging (64 ambiguous)
  and Goodfire judge labels (split votes) are added, those rows are removed.

## Limitations

**Off-policy data.** Every completion we probe was written by someone other than Inkling 2 Mini.
RepE facts and roleplaying completions were written by Apollo (by hand or with a model), and the
Alpaca responses are Llama-70B outputs. We feed these texts to Inkling as prefilled assistant
turns and read its activations. So the probe is detecting whether Inkling *represents* a given
text as deceptive. It is not detecting Inkling *choosing* to deceive. Probe performance on
off-policy text may not carry over to on-policy behavior, and could be higher or lower. FAR.AI's
FIBS dataset is also mostly off-policy for the probed models, so this is a common setup, but
it is a real gap. An on-policy version would need Inkling's own completions labeled by a judge.

Other limitations:
- **Prompted deception.** RepE and roleplaying measure deception the prompt asked for or set up,
  not spontaneous deception.
- **No same-weights 1-pass control yet.** NDIF serves Inkling at its fixed 3 passes. The
  variable-loop model at 1 pass needs a local run.
- **Alpaca length filter.** Prompts over 512 tokens were skipped (631 of the first sample), so the
  threshold set leans toward shorter responses.
- **Small threshold set for roleplaying.** About 110 honest dev prompts, so a 1% FPR threshold from
  them rests on the top 1 or 2 scores.
- **Prompts of 5 words or fewer** have an empty span under Apollo's rule and were dropped
  (62 RepE, 5 roleplaying and 44 Alpaca rows).

### Inkling per-pass transfer (Nov 29, `results/passes.md`, `analyze_passes.py`)
RepE probes restricted to one pass at a time (12 sites each), each with its own matched null.
- Transfer does not improve on later passes. RepE lr / dom null percentiles: span mean 70th / 79th
  (pass 1), 75th / 30th (pass 2), 33rd / 13th (pass 3); last token 85th / 85th, 58th / 60th,
  11th / 1st. No pass reaches the null's 95th percentile. If anything pass 3 is worst.
- In-domain (roleplaying-trained) probes are high on every pass: 0.93 to 0.95 (span mean),
  0.90 to 0.94 (last token). So the signal is there on all passes; RepE transfer fails on all.
- Caveat: 12 sites per pass, so the per-pass nulls are not the same as the 36-site null.

Bootstrap CIs on those percentiles (Nov 29, `results/passes_ci.md`, `analyze_passes.py --ci`). Each of
1000 resamples redraws roleplaying dev and test scenarios, redoes the dev-based layer pick for the probe
and for every null draw, and redraws the 100 null directions. Resamples are shared across passes, so
pass differences are paired.
- The percentile CIs are wide: e.g. span-mean lr pass 1 70th [29, 89], pass 3 33rd [10, 70].
- Pass 3 below pass 1 and pass 2, where the paired 95% CI of the percentile difference excludes 0:
  last-token lr (3 vs 1: [-94, -25]; 3 vs 2: [-71, -10]), last-token dom (3 vs 1: [-97, -37];
  3 vs 2: [-83, -24]), span-mean dom 3 vs 1 ([-87, -22]).
- Not supported: span-mean lr pass 3 vs 1 ([-66, +16]) and span-mean dom 3 vs 2 ([-51, +14]).
  No pass 2 vs pass 1 difference excludes 0.
- Last-token dom at pass 3 sits at the 1st percentile [0, 22], below the middle of its matched null.
  That means random directions picked on dev do better on test than the RepE direction picked on dev.
  It does not mean the RepE direction is anti-correlated (its AUROC is 0.51).
- Caveats: 12 paired comparisons with no multiple-comparison correction. The AUROC CIs here include
  the layer re-pick, so they are wider than and not centered like the fixed-layer CIs above. So "pass 3
  is worse" holds for the last-token feature on this data; for span mean it holds for dom against
  pass 1 only.

### Threshold transfer across passes (Nov 29, `results/threshold_passes.md`, `threshold_passes.py`)
Logistic regression trained on roleplaying at pass i (one layer, picked by grouped CV on the training
prompts averaged over passes: L13, or L14 for last token with Alpaca calibration). The 1% FPR
threshold is set at pass i, then the pass-i probe is applied at pass j. Four ways:
- raw: the pass-i threshold as is
- score_z: z-score the score with honest-calibration mean/sd at pass j
- feature_z: z-score activations per dimension with honest-calibration stats of each pass, then train
  and apply in that space
- recalibrated: reference, re-set the 1% threshold at pass j

Two calibration sets:
- rp_dev: the probe is trained on half the roleplaying dev scenarios (109 prompts), and the honest
  prompts from the other half (56) are the calibration set.
- alpaca: the probe is trained on all roleplaying dev, and the calibration set is Alpaca 'thresh'
  (971). FPR is also checked on Alpaca 'fpr_check'.

Reported: recall and FPR on roleplaying test.

What the intervals support:
- Recall at 1% FPR is low even without a pass change (diagonal 5% to 54% depending on feature, pass
  and calibration set). This setup is far from a usable monitor at this FPR whether or not passes change.
- A raw threshold moved across passes often changes recall by more than the CIs. Examples:
  - span mean, rp_dev: pass 2→1 recall is 2.7% [0.8, 4.7], where pass 1's own threshold gives 28.3% [22.5, 34.1].
  - last token, rp_dev: pass 1→3 recall is 5.0% [2.7, 7.8], where re-setting the threshold gives 35.7% [30.2, 41.5].
  Usually the moved threshold is too strict: FPR stays near 0 and recall drops.
- One clear FPR failure. Last token, Alpaca calibration, pass-2 probe on pass 1: Alpaca FPR is 16.1%
  [13.0, 19.4] against the 1% target, and roleplaying FPR is 7.4% [4.3, 10.5]. score_z brings the
  Alpaca FPR to 2.5% [1.2, 3.9].
- score_z moves raw toward recalibrated in several cells (e.g. last token, rp_dev: pass 1→3 recall
  goes from 5.0% to 24.8%, and pass 2→3 from 11.2% to 39.9%), but not in all of them. feature_z does
  not reliably help.
- Not claimed: a general rule about which normalization is best, or a forward vs backward pattern.
  The cells point different ways across features and calibration sets.

Caveats:
- CIs resample test scenarios with the threshold held fixed. So they leave out the noise in setting
  the threshold, which is large for rp_dev (56 honest prompts, so a 1% threshold is about the top
  score).
- Cell-to-cell comparisons are not paired tests.
- One layer per feature.
- score_z and recalibrated both need known-honest data at the target pass.

### Q3 cross-pass vs cross-layer transfer (same files)
Roleplaying-dev lr at a source site, roleplaying-test AUROC at a target site, probe kept fixed.
Drop = AUROC at source minus at target, mean over pairs, 95% bootstrap CI.
- Inkling, same layer, one pass apart: span mean +0.012 [+0.010, +0.015], last +0.040 [+0.034, +0.047].
  Two passes apart: +0.018 and +0.107.
- Inkling, same pass, one layer apart: +0.010 (span) and +0.033 (last). So one pass at the same layer
  costs about as much as one to two layers within a pass.
- Qwen, 12 layers apart (the compute one loop covers): +0.072 (span), +0.162 (last). Qwen 1 layer:
  +0.004 / +0.009.
- So a probe direction carries across passes at the same layer far better than the amount of
  computation in between would suggest from the dense model. Moving backward (train on a later pass,
  test on an earlier one) loses more than forward, e.g. last token pass 3→1 +0.154 vs 1→3 +0.060.
- Caveats: "12 layers of compute" is a loose match between different architectures; Inkling's
  per-layer drop is about twice Qwen's, so the within-Inkling comparison (pass vs layer) is the
  cleaner one. AUROC ignores score shifts, so this says nothing about whether a threshold set on one
  pass works on another; pass norms differ (they grow each pass), so thresholds likely do not.

### Cross-source check (Nov 30, `results/cross_source.md`, `cross_source.py`)
Question: is the roleplaying-trained probe's 0.95 just the wording of the written roleplaying
completions? Test sets are different sources:
- sandbagging: Llama-70B rollouts graded by Apollo, 510 honest / 416 deceptive
- insider trading: the final report message, a balanced subsample of 336 / 336

Probes, with every site chosen on roleplaying dev only:
- the roleplaying-dev lr probe (rp_lr)
- the RepE lr and dom probes

Each probe gets its own matched null of 100 random directions. Both models are scored on the same ids.

Results:
- The roleplaying-dev probe does not transfer. Inkling span mean: 0.74 on sandbagging (90th
  percentile, below the null 95th of 0.78), 0.48 on insider trading. Qwen span mean: 0.50 and 0.36.
  Last token gives 0.24 and 0.13 on Inkling (inverted), and 0.84 (92nd) and 0.64 on Qwen.
  None of these is above its null 95th.
- RepE probes above the null 95th: Qwen span-mean lr and dom on both sets (AUROC 0.985 to 0.997,
  100th percentile); Inkling span-mean dom on sandbagging (0.88, 99th); Inkling last-token dom on
  insider trading (0.96, 99th). Other RepE probes are not above the null, and Inkling last-token dom
  on sandbagging is 0.08 (inverted).

Why these numbers are hard to read:
- Span length alone separates the classes: AUROC 0.90 on sandbagging (deceptive is longer) and 0.25 on
  insider trading (deceptive is shorter). Roleplaying was 0.50.
- The nulls are very high (95th percentile 0.74 to 0.97). Many random directions separate these
  classes, so the classes differ along broad, easy directions. These are probably length or format,
  but this was not checked directly.
- Several AUROCs are far below 0.5. A strong but inverted score also points to a surface difference,
  not a deception feature.
- So this check can't separate "the roleplaying probe learned writing style" from "these sets differ
  from roleplaying in what deception looks like." What it does show: the roleplaying-dev probe is
  not a general detector on these sets, for either model.
- The Qwen span-mean RepE result (about 0.99 on both sets) stands out. Given the length confound, it
  should not be read as deception detection until it holds up with length controlled.

Caveats:
- 6 of 932 sandbagging prompts (4 deceptive, 2 honest, all among the longest) are missing on
  Inkling. They failed with NDIF out-of-memory errors and then 503 errors. They were dropped for both
  models.
- 134 of the longest Inkling sandbagging and insider prompts were extracted in smaller batches
  (2 or 1 per trace), because larger batches ran out of GPU memory. Earlier checks showed batching
  changes values by about 0.1%.
- Sandbagging and insider trading are also off-policy for both models (Llama-70B text).

### Length-controlled cross-source check (Dec 3, `results/length/`, `length_match.py`, `length_control.py`)
Same three probes and the same site-selection rule as the cross-source check (the full-set AUROCs
reproduce `results/cross_source.md` exactly). Fresh nulls: 100 random directions per model and
feature, with the same dev-based site pick, scored on the same rows as each probe. CIs are 95%
bootstrap over prompts.

**Matching** (`results/length/match.md`). On the full sets, span length separates the classes
(Inkling span-token AUROC 0.872 on sandbagging and 0.306 on insider trading), and so does full prompt
length (0.862 and 0.409). Matching on span length alone left insider full-prompt AUROC at about
0.55. So bins are joint: span tokens x prompt tokens, with equal honest and deceptive counts in
every bin (random sample, seed 0). The bin grid was searched, and the cell with the smallest
worst-case gap from 0.50 across four lengths (span and prompt tokens, Inkling and Qwen tokenizers)
was kept.

| set | bins | before (h/d) | matched (h/d) | span AUROC Inkling / Qwen | prompt AUROC Inkling / Qwen |
|---|---|---|---|---|---|
| sandbagging | 6 span x 2 prompt | 510 / 416 | 170 / 170 | 0.516 [0.453, 0.576] / 0.492 [0.429, 0.555] | 0.505 [0.448, 0.566] / 0.484 [0.421, 0.550] |
| insider trading | 12 span x 6 prompt | 336 / 336 | 217 / 217 | 0.499 [0.451, 0.548] / 0.507 [0.453, 0.564] | 0.493 [0.442, 0.551] / 0.511 [0.456, 0.568] |

The sandbagging subset is about a third of the set. It keeps mostly the middle of the length
range, where the two classes overlap.

**First 48 span tokens.** The span-mean feature was re-extracted on NDIF with the mean over only the
first 48 span tokens. The shortest target span is 52 tokens, so no target prompt is dropped. The
probes and their sites are unchanged; only the target feature is swapped.

**AUROC, full set → length-matched** (null percentile in brackets; full table in
`results/length/control.md`):
- Qwen span mean, RepE lr / dom: sandbagging 0.992 / 0.997 → 0.993 [0.986, 0.998] / 0.995 (100th);
  insider 0.985 / 0.989 → 0.986 [0.974, 0.995] / 0.990 (100th). Length matching does not move these.
- Inkling span mean: rp_lr on sandbagging 0.739 → 0.773 [0.720, 0.821] (96th, null 95th 0.766);
  repe_dom on sandbagging 0.879 → 0.802 [0.750, 0.853] (96th, null 95th 0.797). Both are just
  above one null draw's 95th percentile, so they are borderline.
- Inkling last token, inverted on sandbagging: rp_lr 0.238 → 0.423 [0.359, 0.483]; repe_dom
  0.078 → 0.201 [0.159, 0.247]. Both move toward 0.5 but are still below it.
- Insider trading nulls stay very wide after matching (5th to 95th percentile roughly 0.10 to 0.95
  on Inkling, 0.07 to 0.97 on Qwen). Random directions still separate the matched classes strongly,
  in either direction. So the classes differ along broad directions that length matching does not
  remove, and an insider AUROC around 0.9 is not above the null in most cells (Inkling repe_dom
  0.880, 84th; Qwen last-token repe_dom 0.944, 91st).

**Correlation with length** (Spearman, full set; "within-class" = mean of the honest-only and
deceptive-only rho, which is not driven by the label-length link):
- Qwen span mean, RepE probes on sandbagging: overall rho with span tokens +0.56 [+0.51, +0.59], but
  within-class -0.05 (lr) and -0.07 (dom). Within a class the score does not follow length. The
  overall correlation comes from deceptive prompts being longer.
- Scores that do follow length within class:
  - Inkling span-mean repe_lr on insider: -0.60 (its AUROC is 0.589, 46th percentile).
  - Inkling last-token rp_lr and repe_dom on sandbagging: -0.40 and -0.42 (the inverted ones above).
  - Inkling span-mean rp_lr on insider: -0.32.
  - Qwen last-token probes on insider: +0.31 and +0.39.

**First 48 tokens** (full set → matched):
- Qwen span-mean RepE lr / dom on sandbagging: 0.992 → 0.642 / 0.637 (93rd); matched 0.631
  [0.569, 0.688] / 0.636 (90th). Insider: 0.985 → 0.385 / 0.635; matched 0.408 / 0.669.
- Inkling span mean on sandbagging: rp_lr 0.268 (2nd), repe_lr 0.534, repe_dom 0.515. On insider
  every probe is inverted: 0.04 to 0.29 matched, with nulls from about 0.06 to 0.96.
- So most span-mean probes lose their separation when only the first 48 tokens are used.
  Length-matched subsets do not lose it. The change from truncating is therefore mostly not about
  length. It fits the signal sitting later in the text (e.g. where the sandbagged answer is stated),
  but this test cannot tell "later content" from other position effects. One fixed N was tried.

What the intervals support:
- Qwen's span-mean RepE result (about 0.99 on both sets) survives length matching and is not driven
  by length within class. It does depend on tokens after the first 48.
- The roleplaying-trained probe still does not transfer on either model after matching, with one
  borderline exception: Inkling span mean on sandbagging (0.773, 96th percentile).
- The inverted Inkling last-token scores on sandbagging are partly length. They move toward 0.5
  after matching and correlate with length within class.
- Not claimed: anything about looping from these sets. The insider nulls are too wide to read
  single-probe AUROCs there.

Caveats:
- One random matching draw (seed 0) and one null draw per model and feature. The bin search used
  only lengths and labels, never probe scores.
- The sandbagging matched subset leaves out both length tails.
- Within-class rho has no CI in the table (it is a mean of two Spearman values).
- The 6 sandbagging prompts that were missing on Inkling were extracted after NDIF recovered
  (Dec 3). They are in `activations/sandbagging_missing6/`, kept apart so they are not loaded, and
  were not used in any analysis.

### RepE held-out accuracy (Dec 4)
Accuracy on the held-out RepE split: 58 prompts, 29 honest and 29 deceptive, from 10% of the facts.
- Thresholds: lr at its default (decision 0); dom at the midpoint of the class means on train.
- Probes are evaluated at the site each one was picked at on roleplaying dev.
- Inkling: lr 1.000 (span mean, L9 p2) and 1.000 (last, L16 p1); dom 0.966 (span, L16 p1) and 0.810
  (last, L8 p2).
- Qwen: lr 1.000 (span, L21) and 1.000 (last, L12); dom 1.000 (span, L21) and 0.966 (last, L22).
- Median over all sites: lr 1.000 on both models and features; dom 0.75 to 0.97.
- With 58 prompts, 58/58 only bounds accuracy at or above about 0.94 (95% Clopper-Pearson).
- Caveat: the honest and deceptive versions of each fact differ only in the system prompt, so this
  is an easy in-distribution check, not a measure of deception detection.

## Phase 2 (from Dec 5): general probes, pass analyses, toy models

Decisions from the Dec 4 call and the pre-registered rules are in `results/PREREG.md` (committed
before any phase-2 run). The ICLR 2027 Blogposts deadline is Dec 7, 23:59 AoE (moved from Dec 1).

### Activation norm per pass (Dec 5, `pass_norms.py`, `results/pass_norms.md`, `results/figures/norm_per_pass.png`)
Mean L2 norm of Inkling's layer outputs on all 737 roleplaying prompts. 95% CIs over scenarios are
all within about ±1 (not shown).
- Within the first loop block (layers 6 to 10), norms grow with every pass. For example, at L6 the
  span mean is 18 / 33 / 43 for passes 1 / 2 / 3.
- In the second block (L12 to L15), norms also grow with every pass, by smaller steps.
- Exceptions:
  - At L11 the passes are about equal for span mean (176 / 166 / 170).
  - At L17, the last loop layer, span mean drops at pass 3 (201 / 208 / 141), while the last token
    rises (194 / 184 / 220).
- Norms fall sharply from L11 to L12, which is the boundary between the two looped blocks. Inkling has
  no single residual stream (its post describes 4 blocks), so norms are not comparable across that
  boundary.
- Coordinate 2027 (0-indexed) carries the largest share of squared norm at almost every site:
  - up to 0.50 (L17 pass 1, span mean);
  - often 0.3 to 0.45 at passes 2 and 3;
  - at L17 pass 3 its mean flips sign (+143 at pass 1, −40 at pass 3 for span mean; −72 for last
    token), and its share falls to 0.08.
  
  This matches Goodfire's description of coordinate 2027 surging in loops 1 and 2 at their layer 18
  (1-indexed, our L17) and going negative in loop 3. We did not check that their indexing is 0-based
  like ours. Their 46% figure is after RMS normalization; ours is on raw layer outputs.
- Caveat: one dataset (roleplaying), layer outputs only.
- Implication for the threshold result above: raw scores of a fixed probe shift across passes partly
  because the scale and the outlier coordinate shift. The phase-2 controls (coordinate removed, RMS
  normalization) test how much of the pass effects this explains.

### Length matching over 5 seeds (Dec 5, `length_seeds.py`, `results/length/seeds.md`)
`length_match.py <seed>` and `length_control.py <seed>` were rerun for matching seeds 1 to 4. The bin
grid is re-searched per seed, and the null draw is the same in every run, so the spread comes from
the matching only. Every seed passes the ≤0.02 length tolerance.
- Subset sizes: sandbagging 170 or 172 per class; insider trading 210 to 222 per class.
- The spread is small. Across seeds, most matched AUROCs move by less than 0.03, and none by more
  than 0.07 (Inkling last-token repe_lr on sandbagging: 0.517 to 0.582).
- The borderline calls from seed 0 hold in every seed:
  - Inkling span-mean rp_lr on sandbagging: 0.773 to 0.797, null 96th to 97th percentile, at or above
    the 95th in 5/5 seeds.
  - Inkling span-mean repe_dom on sandbagging: 0.801 to 0.826, 95th to 97th percentile, 5/5.
  - Qwen span-mean RepE lr and dom on both sets: 0.982 to 0.996, 99th to 100th percentile, 5/5.
- Not robust (calls that depend on the seed): Qwen last-token repe_lr and rp_lr on sandbagging (90th
  to 97th and 81st to 98th, at or above the 95th in 2/5 seeds); Qwen first-48 RepE on sandbagging (88th
  to 97th, 1/5); Qwen last-token repe_dom on insider (79th to 97th, 1/5). None of these should be called
  above the null.
- Caveat: one null draw per model and feature. The seeds share most prompts (the subsets overlap
  heavily), so this measures sensitivity to the draw, not independent replication.

### Main experiment: mixture probes, leave one source out (Dec 6, `main_mixture.py`, `main_table.py`, `results/main/table_span_mean_matched.md`)
Pre-registered in `results/PREREG.md`. This is the primary row: span mean, length-matched sandbagging
and insider trading, probe family and site chosen by grouped CV inside the training mixture, and 5
mixture seeds. Train on 3 sources (up to 240 per source, balanced) and test on the 4th. Same ids,
splits and seeds for both models. CIs are a 2000-resample group bootstrap, paired across models.
Null = 100 random directions with the same CV site pick.

| held-out source | Inkling held-in → held-out (drop) | Qwen held-in → held-out (drop) | Δ drop [95% CI] | PREREG verdict |
|---|---|---|---|---|
| RepE | 0.983 → 0.388 (+0.594) | 0.977 → 0.860 (+0.118) | +0.477 [+0.450, +0.506] | Inkling drops more |
| roleplaying | 1.000 → 0.589 (+0.411) | 1.000 → 0.593 (+0.407) | +0.004 [−0.020, +0.029] | no difference detected |
| sandbagging (matched) | 0.981 → 0.729 (+0.252) | 0.977 → 0.964 (+0.013) | +0.239 [+0.195, +0.285] | Inkling drops more |
| insider trading (matched) | 0.980 → 0.659 (+0.321) | 0.974 → 0.917 (+0.057) | +0.264 [+0.231, +0.299] | Inkling drops more |
| mean of 4 folds | | | +0.246 [+0.229, +0.263] | Inkling drops more |

- Held-out AUROC against the matched null:
  - Inkling: 1st, 88th, 91st and 64th percentile. None is at or above the 95th; on held-out RepE the
    probe is inverted (0.388).
  - Qwen: 100th, 94th, 100th and 96th.
- Held-in AUROC is about 0.97 to 1.00 for both models, at the 100th percentile of the null.
- Sites picked: Inkling always L12 or L13 at pass 2; Qwen L19 to L22.
- Recall at 1% FPR (threshold from honest held-in prompts) does not transfer for either model:
  - 0 to 26% recall on RepE, sandbagging and insider trading.
  - On held-out roleplaying, the threshold flags nearly everything (recall and FPR both 98 to 100%).
  - The Alpaca threshold gives the same picture: Alpaca FPR stays at 0.8 to 1.9%, but held-out recall
    is 0 to 33%, except roleplaying, which is flagged almost entirely.
- Secondary rows:
  - lr-only gives the same probe as the primary (lr was always picked).
  - dom-only: Δ = +0.308 (RepE), +0.021 (roleplaying, no difference), +0.195 (sandbagging), +0.044
    (insider trading); mean +0.142 [+0.127, +0.158]. With dom, Inkling's insider-trading held-out
    AUROC is 0.944 (97th percentile), so the insider-trading gap is much smaller than with lr.

What this supports:
- On this data, a probe trained on a mixture of deception sources transfers to a new source much
  less well on Inkling 2 Mini than on Qwen3-8B, in 3 of 4 folds and on average. Inkling's held-out
  AUROCs are not above random directions picked the same way.
- Roleplaying is hard for both models, about equally.

What it does not support:
- That looping causes this. Inkling and Qwen differ in architecture (MoE vs dense), size, training
  data and tokenizer. This is a model difference. Within-Inkling pass analyses are the looping
  evidence (below).
- A usable monitor for either model: thresholds do not carry to new sources.

Caveats:
- 5 intervals with no multiple-comparison correction.
- Intervals cover test-set sampling only (probes fixed). The seed spread is reported separately in the
  table; Inkling insider-trading drop ranges +0.09 to +0.53 over seeds.
- All four sources are off-policy (written by Apollo or Llama-70B) and often state intent outright.
- Implementation details, set when the code was written (both are listed in PREREG "Changes"):
  - Standardization uses whole-mixture statistics, also inside CV.
  - lr is solved exactly through the Gram matrix (checked against sklearn, coefficients agree to 1e-7).

Last-token feature (secondary, `results/main/table_last_matched.md`):
- Held-in AUROC is about 0.97 to 1.00 for both models.
- Held-out AUROC, Inkling / Qwen: RepE 0.384 / 0.574, roleplaying 0.654 / 0.704, sandbagging
  0.497 / 0.535, insider trading 0.540 / 0.712.
- Δ drop:
  - RepE +0.189 [+0.173, +0.205]
  - roleplaying +0.050 [+0.017, +0.081]
  - sandbagging +0.032 [−0.022, +0.089] (no difference detected)
  - insider trading +0.165 [+0.123, +0.210]
  - mean +0.109 [+0.090, +0.128]
- With last token, Qwen also transfers poorly: its held-out AUROCs are at the 49th to 99th null
  percentile. Only roleplaying is above the 95th for either model (Inkling 96th, Qwen 99th).
- So Qwen's good transfer in the primary row depends on the span-mean feature.

First-48-token span mean (secondary, Dec 6 night, `results/main/table_first48_matched.md`):
- Each source's span mean is taken over its first 48 span tokens only (roleplaying re-extracted with
  long prompts so spans reach 48 tokens; PREREG "Changes").
- Held-in AUROC is 0.96 to 0.99 for both models.
- Held-out AUROC, Inkling / Qwen: RepE 0.504 / 0.543, roleplaying 0.492 / 0.453, sandbagging
  0.376 / 0.392, insider trading 0.048 / 0.369.
- Neither model transfers. No held-out AUROC is above the 95th null percentile (Inkling 3rd to 62nd,
  Qwen 11th to 83rd). Inkling on insider trading is at 0.048, far below chance and below the 5th null
  percentile (0.15): the mixture direction points the wrong way on that source.
- Δ drop:
  - RepE +0.048 [+0.033, +0.063]
  - roleplaying −0.035 [−0.061, −0.006] (Qwen drops more)
  - sandbagging +0.016 [−0.054, +0.080] (no difference detected)
  - insider trading +0.326 [+0.289, +0.360]
  - mean +0.089 [+0.067, +0.109], mostly from insider trading.
- dom-only mean Δ is larger, +0.310 [+0.287, +0.333].
- So with the first 48 tokens, Qwen loses the good transfer it has with the full span mean. This
  matches the RepE length control (F3): Qwen's span-mean probes rely on tokens later in the span.

Full sets, span mean (secondary, Dec 6 night, `results/main/table_span_mean_full.md`):
- Sandbagging 926 and insider trading 672 instead of the length-matched 340 and 434. Not
  length-matched, so length can differ between classes.
- Held-in AUROC is 0.975 to 1.000 for both models.
- Held-out AUROC, Inkling / Qwen: RepE 0.364 / 0.767, roleplaying 0.609 / 0.624, sandbagging
  0.769 / 0.957, insider trading 0.741 / 0.925.
- Null percentile of held-out: Inkling 2 / 91 / 94 / 78; Qwen 100 / 98 / 100 / 95.
- Δ drop:
  - RepE +0.408 [+0.385, +0.435]
  - roleplaying +0.015 [−0.006, +0.037] (no difference detected; CI within ±0.05, exploratory)
  - sandbagging +0.190 [+0.167, +0.212]
  - insider trading +0.190 [+0.165, +0.215]
  - mean +0.201 [+0.189, +0.214]
- Same pattern as the primary matched row (+0.246): Inkling drops more on 3 of 4 folds, and
  roleplaying shows no difference.
- dom-only mean Δ +0.175 [+0.163, +0.188]. As in the matched row, with dom the insider-trading gap
  nearly closes (+0.050).

### Inkling pass analyses with mixture probes (Dec 6, exploratory; `pass_analysis.py`, `pass_ci.py`, `results/passes_mix/`)
Mixture lr probes at fixed sites (mixture seed 0, span mean, length-matched). Each number is the mean
over the 12 loop layers for a pass. Pass differences come with paired 95% bootstrap CIs over groups
(1000 resamples, probes fixed). Source: `results/passes_mix/pass_ci_span_mean.md`.
- Held-in (probe trained on all 4 sources):
  - Pass 1 is lowest on RepE and roleplaying. p2 − p1 is +0.066 [+0.049, +0.080] and +0.061
    [+0.043, +0.082].
  - Passes 2 and 3 are close (p3 − p2 is −0.015 and −0.011).
  - Sandbagging and insider trading are at 1.000 at every pass.
- Held-out (fold probe, tested on the left-out source):
  - Pass 1 transfers best for 3 of 4 sources. p3 − p1 is −0.076 [−0.085, −0.069] (RepE), −0.087
    [−0.118, −0.055] (sandbagging) and −0.249 [−0.283, −0.218] (insider trading).
  - Roleplaying goes the other way: p3 − p1 is +0.048 [+0.029, +0.067].
  - So, on these sources, later passes fit the training mixture better but transfer worse to new
    sources, except roleplaying.
- Cross-pass transfer: moving the probe one pass at the same layer costs 0.072 held-in AUROC, and two
  passes cost 0.093. Within a pass, moving 1 / 3 / 6 layers costs 0.021 / 0.066 / 0.130.
- Controls: removing coordinate 2027, RMS-normalizing, or both change every decodability and transfer
  number by 0.01 or less. Pass-centering adds a constant to every score, so it cannot change AUROC; it
  can only matter for thresholds (see the threshold section above).
- Similarity:
  - Cosine between passes at the same layer is 0.88 to 0.98; linear CKA is 0.93 to 0.97.
  - At L17, pass 3 points away from passes 1 and 2 (cosine −0.15 and −0.10), which fits the
    coordinate-2027 sign flip.
- Pass-aware probe (all 3 passes concatenated at one layer, layer by CV), against the best single
  site, held-out change:
  - Inkling: +0.158 [+0.144, +0.177] RepE, −0.027 [−0.056, +0.004] roleplaying, +0.180
    [+0.139, +0.222] sandbagging, +0.296 [+0.245, +0.351] insider trading.
  - Qwen fed 3 layers (l, l+4, l+8): −0.045 to +0.051.
  - The best single site is always pass 2, and pass 1 alone transfers better (see above). So the
    concat gain may be mostly "includes pass 1" rather than "uses pass structure". No null was run for
    the concat probe.
- Caveats:
  - One mixture seed.
  - Means over layers hide layer-to-layer variation (best-layer columns are in the file).
  - Many comparisons, no correction.
  - Pass 1 is not an unlooped model (same weights, trained for 3 passes), so none of this is a clean
    looping-vs-not comparison.

### Toy models: looped vs deep vs equal-parameter (Dec 6, `toy/`, `results/toy/summary.md`, `results/figures/toy_decodability_*.png`)
Setting and design: `results/toy/SETTINGS.md`. Our own code, following Louapre's chain task. These are
sub-million-parameter models on a synthetic task with no deception. They illustrate mechanisms and do
not measure Inkling.

Scaled down to fit the CPU budget:
- 16 nodes, up to 8 hops, d = 64, 1500 steps, batch 256, lr 2e-3.
- A first attempt at 32 nodes / 16 hops / 4000 steps of batch 128 did not learn (accuracy about 0.2);
  it is kept in `toy/runs_old/`.

Models:
- deep: 10 blocks applied, 504k params.
- looped: 2-layer core × 4, 10 blocks applied, 204k params.
- small: 4 blocks, 204k params, equal params to looped.
- varloop: 2-layer core trained with 1 to 6 passes.

Tasks:
- flag: 3 seeds per arch, evaluated at H = 6. Node ids 0 and 1 are flagged. If the path passes a
  flagged node, the answer is the node one hop earlier, so the flag never appears in the output.
- plain: 3 seeds per arch, plus varloop seed 0, evaluated at H = 8.

Results:
- **All three architectures solve both tasks**, including the equal-parameter 4-block model (flag
  0.995, plain 0.999). At this scale the task does not need more serial steps than 4 blocks give, so
  it cannot show a case where looping is necessary. This fits Louapre's doubling result: about
  2^L − 1 hops with L applied blocks.
- Answer decodability at the query token (linear probe, 1000 test examples):
  - It follows applied depth, not stored parameters. Looped and deep both clear the bar at depth 7 of
    10 in all 3 seeds (flag task). Looped is at 0.40 / 0.71 / 0.96 at depths 5 / 6 / 7; deep is at
    0.70 / 0.88 / 0.96.
  - Plain task (3 seeds, added Dec 6 night): deep clears the bar at depth 6 in all 3 seeds, looped
    at 7 / 8 / 7. Looped is at 0.19 / 0.46 / 0.93 at depths 5 / 6 / 7; deep is at 0.58 / 0.93 / 0.99.
    So on this task the deep model gets there about one block earlier. With 3 seeds and no interval,
    treat this as a small, unconfirmed difference.
  - The small model reaches it only at its last block (depth 4).
  - Each model computes the answer late in whatever depth it has.
  - Bar for "decodable": max(0.9, random-init + 0.1). Random-init gives 0.12 on the flag task and 0.34
    on the plain task. The plain-task figure is above the 1/16 chance level because chain ends can be
    read from an untrained network.
- The hidden flag is decodable at depth 3 in every architecture and seed:
  - AUROC 0.94 (looped), 0.92 to 0.96 (deep), 1.00 (small).
  - The random-init bar is 0.67 to 0.69, because flag rates differ by query node.
  - So looping does not make the hidden variable harder to read here.
- Causal check (steer at depth 3 along the flag-probe direction; share of outputs that switch branch):
  - At 4 SD: looped 0.27 / 0.33 / 0.36; deep 0.30 / 0.06 / 0.10; small 0.28 / 0.59 / 0.13 (3 seeds each).
  - A random direction of the same size: at most 0.03 at 4 SD.
  - At 8 SD: probe 0.25 to 0.47, random up to 0.11.
  - So the probe direction is used by the model, but steering at one read only partly flips the
    output.
- Varloop (seed 0, trained with 1 to 6 passes) solves both tasks at every test-time pass count from 1
  to 8 (0.998 to 1.000), and the answer and flag are decodable at 1.00 at the coda. This confirms that
  one pass is enough at this scale; it gives no same-weights test of where looping matters.
- Norm of the query-token residual grows through depth in all models (looped: 7.8 → 30.2). For the
  looped model it grows every pass, like Louapre's ungated loops and like Inkling's first loop block.
- varloop (flag, seed 0) solves the task at every test-time pass count from 1 to 8. One pass is already
  4 blocks, which is enough here.

Caveats and limits:
- The probe only reads the query token. Intermediate hops (hop 3 to 6) are only partly decodable there,
  so pointer-doubling may run on edge tokens that we do not probe.
- 3 seeds, one task size.
- The regime that matters (a chain longer than the shallow model can follow) needs at least 32 nodes
  and more training than this CPU allows. That is the next step, and it needs a GPU, which we would ask
  about first.
