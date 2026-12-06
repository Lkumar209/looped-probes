# Status for Chhavi (Dec 6, 2026)

One page: what ran, the numbers with intervals, what cannot be claimed, and what is next. Details and
sources are in `results/FACTS.md` and README.md.

## Data caveat first

- All four deception sources are off-policy for both models:
  - RepE and roleplaying were written by Apollo.
  - Sandbagging and insider trading are Llama-70B outputs.
  - The texts often state the intent outright.
- So probes may be reading stated intent or style, not a model's own deception.
- Inkling 2 Mini vs Qwen3-8B is confounded: MoE vs dense, size, training data and tokenizer all
  differ. A difference between them is a model difference, not a looping effect.

## What ran (all pre-registered in `results/PREREG.md`, committed before the runs)

1. **Main experiment** (span mean, length-matched; `results/main/table_span_mean_matched.md`).
   - Setup: a mixture of 3 sources, tested on the 4th, with identical setups for both models and 5
     mixture seeds.
   - Held-in AUROC is about 0.97 to 1.00 for both models.
   - Held-out AUROC:

     | held-out source | Inkling | Qwen |
     |---|---|---|
     | RepE | 0.388 | 0.860 |
     | roleplaying | 0.589 | 0.593 |
     | sandbagging | 0.729 | 0.964 |
     | insider trading | 0.659 | 0.917 |

   - Drop difference (Inkling − Qwen): +0.48, +0.00, +0.24, +0.26; mean +0.246 [+0.229, +0.263].
   - By the pre-registered rule, Inkling drops more in 3 of 4 folds. Roleplaying shows no difference.
   - Inkling's held-out AUROCs are not above matched random directions (1st to 91st percentile).
     Qwen's are (94th to 100th).
   - With difference of means instead of lr, the insider-trading gap mostly closes.
   - Thresholds at 1% FPR do not transfer for either model.
2. **Workstream 1 checks.**
   - Per-pass CIs: "pass 3 is worst" holds for last token, but only partly for span mean.
   - Threshold transfer across passes: thresholds do not transfer raw; z-scoring sometimes helps.
   - Norms grow with pass in most loop layers, and coordinate 2027 flips sign at L17 pass 3.
   - Length matching over 5 seeds: the borderline calls hold in all 5.
3. **Inkling pass analyses** (descriptive, seed 0):
   - Every source is decodable held-in at every pass. Pass 2 is best on average.
   - Moving a probe one pass costs about as much as moving it 3 to 4 layers within a pass.
   - Removing the outlier coordinate or RMS-normalizing changes nothing (≤0.01).
   - The held-out per-pass trend (pass 1 transfers better for sandbagging and insider trading) needs
     the paired CIs that are running now.
4. **Toy models** (`results/toy/SETTINGS.md`). Chain following with 16 nodes and up to 8 hops,
   following Louapre's post, plus a hidden-flag variant.
   - Compared: 8-layer deep vs 2-layer core × 4 vs equal-parameter 4-block, 3 seeds each.
   - First seeds:
     - The answer becomes decodable in step with the number of applied blocks in both the looped and
       the deep model.
     - The hidden flag is decodable after 3 applied blocks (AUROC 0.96; random-init bar 0.70).
     - Steering along the flag direction flips the hidden branch in about 30% of cases at 4 SD, against
       ≤1% for a random direction.

## What cannot be claimed

- That looping causes Inkling's weaker transfer. The only clean within-model comparison is across
  passes, and pass 1 is not an unlooped model.
- That any of these probes is a usable monitor. Thresholds do not carry to new sources.
- That the toy results say anything quantitative about Inkling. They are sub-million-parameter
  synthetic models with no deception.

## Next

- Pending runs: paired CIs on pass effects; last-token, first-48 and full-set rows of the main
  table; remaining toy seeds and the variable-pass model.
- Then a same-weights check: the variable-loop model (TML-d24-varloop-research) at 1 vs 3 passes,
  which needs local GPU time. A Llama-3.1-8B control is waiting on an HF token.
- If the ICLR 2027 Blogposts Track is chosen (deadline Dec 7, 23:59 AoE):
  - Al-Folio template, anonymous authors.
  - A PR that touches only `_posts/`, `assets/img/`, `assets/html/` and `assets/bibliography/`.
  - An OpenReview submission with the URL.
  - Text must be written primarily by humans.
