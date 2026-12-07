# Toy-model setting: options and choice (Dec 5, 2026)

Goal: see what is in the activations of looped vs non-looped transformers trained on identical
data. In particular, at which depth or pass an answer and a hidden variable become linearly
decodable.

Hardware constraint: this runs on Laxya's laptop CPU (8 cores, no usable GPU; torch has no MPS
on this macOS version). No GPU rental without asking. So a setting must train in minutes per
model at about 0.2 to 0.5M parameters, with several seeds.

Criteria:
1. Known intermediate quantities to probe.
2. Needs more serial steps than the layers a shallow model has, so looping can matter.
3. Small enough for many seeds on a CPU.
4. A matched non-looped control is natural.
5. Has a hidden variable that the output never shows.

| candidate | 1 intermediates | 2 serial depth | 3 cost | 4 control | 5 hidden variable | notes |
|---|---|---|---|---|---|---|
| (a) chain following (Louapre) | yes: node h hops down; pointer doubling predicts about 2^t hops after pass t | yes: reach about 2^L − 1 hops with L applied layers (his result) | low: his models are 0.6 to 2M params, 3 to 30 min each on an A10G | yes: same prelude, core and coda, looped vs deep | no, by itself | positions-free set input, read at one query token; easy to probe |
| (b) permutation traversal / state tracking ("Inside the Loop", arXiv 2610.24135) | yes: z_h = π^h(s), probed per layer | yes | high: 100k steps, batch 120, d = 256; their 4×8 and 32-layer runs take about 329 min each on an H200 | yes: untied L·T layers | no | best-documented mechanistic reference: probe staircase, patching, logit lens. Too costly to reproduce here; we cite it for comparison |
| (c) p-hop induction (Sanford et al. 2024, "Transformers, parallel computation, and logarithmic depth") | yes: each hop | yes: log-depth constructions | medium: needs positions and longer sequences | yes | no | close to (a), with sequence order added |
| (d) hidden-flag chain (variant of a) | yes, plus a flag bit | yes | low | yes | **yes**: some nodes are flagged; if the path passes a flagged node, the answer is the node one hop earlier. The output is a node id either way, so the flag is never shown | closest to "monitor what isn't verbalized" |

Citations for (c) and for "Inside the Loop" details: (c) is from memory and should be checked
before citing in the post. The "Inside the Loop" details were read from the arXiv HTML (v2, Nov 16,
2026).

## Choice

Run (a) as the baseline, then (d). Reasons:
- (a) is the quickest to train.
- Its intermediates are known in closed form: the node h hops down.
- Louapre already showed doubling across passes there, so we have a reference.
- (d) adds the hidden variable with no change to the architecture.
- (b) is the better-studied setting, but it is about 100× our CPU budget.

Scaled down from Louapre to fit a CPU:
- 32 nodes, not 64.
- d = 64, not 128; 4 heads.
- Training: up to 16 hops, with a curriculum from 4 to 16 hops over the first 40% of steps.
- 4000 steps, batch 128.
- AdamW, learning rate 1e-3, cosine schedule.
- Plain (ungated) carry, like Inkling: the core is applied to the residual again.

Models: same data and the same steps; 3 seeds each.

| name | blocks applied | blocks stored | params |
|---|---|---|---|
| deep | 1 + 8 + 1 = 10 | 10 | 508k |
| looped (2-layer core × 4) | 1 + 2×4 + 1 = 10 | 4 | 208k |
| small (equal params to looped) | 1 + 2 + 1 = 4 | 4 | 208k |
| varloop (2-layer core, 1 to 6 passes per step) | any | 4 | 208k |

Code: `toy/loop_toy.py` (training), `toy/probe_toy.py` (probes, controls, causal check). Our own
code, written from the post's description; the post's text is CC-BY 4.0, and its script has no
stated license, so it was not copied.

Every toy result is about sub-million-parameter models on a synthetic task with no deception. These
results illustrate mechanisms. They do not measure Inkling.

## Outcome note (Dec 6)
At 16 nodes and up to 8 hops, the equal-parameter 4-block model also solves both tasks. So criterion
2 (needs more serial steps than the shallow model's layers) is **not met** at this scale. The runs
compare looped vs deep at equal applied depth, plus the hidden flag. They do not show a case where
looping is necessary. Meeting criterion 2 needs at least 32 nodes and longer training (GPU).
