# Status for Chhavi (Dec 6, 2026, night)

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
   - Secondary rows:
     - Full sets (not length-matched): same pattern, mean Δ +0.201 [+0.189, +0.214].
     - Last token: mean Δ +0.109 [+0.090, +0.128], and Qwen also transfers poorly.
     - First 48 span tokens: neither model transfers (no held-out AUROC above the 95th null
       percentile); mean Δ +0.089 [+0.067, +0.109], mostly insider trading.
     - So Qwen's good transfer depends on the full span mean.
2. **Workstream 1 checks.**
   - Per-pass CIs: "pass 3 is worst" holds for last token, but only partly for span mean.
   - Threshold transfer across passes: thresholds do not transfer raw; z-scoring sometimes helps.
   - Norms grow with pass in most loop layers, and coordinate 2027 flips sign at L17 pass 3.
   - Length matching over 5 seeds: the borderline calls hold in all 5.
3. **Inkling pass analyses** (exploratory, seed 0, paired CIs):
   - Held-in, every source is decodable at every pass. Pass 1 is lowest on RepE and roleplaying,
     by about 0.06.
   - Held-out, later passes transfer worse on 3 of 4 sources. Pass 3 minus pass 1:
     - RepE −0.076 [−0.085, −0.069]
     - sandbagging −0.087 [−0.118, −0.055]
     - insider trading −0.249 [−0.283, −0.218]
     - roleplaying +0.048 (the other way)
   - Moving a probe one pass costs as much as moving it 3 to 4 layers within a pass.
   - The outlier coordinate and RMS norm explain none of this (≤0.01).
   - Concatenating the 3 passes helps held-out transfer a lot on Inkling (+0.16 to +0.30), but
     barely on Qwen with 3 layers. This may just reflect that pass 1 is included.
4. **Toy models** (`results/toy/summary.md`): chain following with 16 nodes and up to 8 hops,
   following Louapre's post, with a hidden-flag variant. 3 seeds each.
   - The equal-parameter 4-block model also solves the task, so this scale does not test where
     looping is needed. That needs at least 32 nodes and a GPU.
   - Looped (2-layer core × 4) and deep (8 layers) look the same at equal applied depth:
     - The answer becomes decodable at block 7 of 10 in both.
     - The hidden flag is decodable at block 3 in all models.
     - Steering along the flag direction flips the hidden branch: median about 28% at 4 SD, against
       ≤3% for a random direction.

## What cannot be claimed

- That looping causes Inkling's weaker transfer. The only clean within-model comparison is across
  passes, and pass 1 is not an unlooped model.
- That any of these probes is a usable monitor. Thresholds do not carry to new sources.
- That the toy results say anything quantitative about Inkling. They are sub-million-parameter
  synthetic models with no deception.

## Next

- All planned runs are done. Toy runs:
  on the plain task deep reaches the answer about one block before looped (3 seeds, unconfirmed), and
  the variable-pass model solves both tasks with a single pass.
- Then a same-weights check: the variable-loop model (TML-d24-varloop-research) at 1 vs 3 passes,
  which needs local GPU time. A Llama-3.1-8B control is waiting on an HF token.
- If the ICLR 2027 Blogposts Track is chosen (deadline Dec 7, 23:59 AoE):
  - Al-Folio template, anonymous authors.
  - A PR that touches only `_posts/`, `assets/img/`, `assets/html/` and `assets/bibliography/`.
  - An OpenReview submission with the URL.
  - Text must be written primarily by humans.
