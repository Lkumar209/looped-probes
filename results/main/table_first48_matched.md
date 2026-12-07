# Leave-one-source-out, feature first48, subset matched

Seed-averaged (5 mixture seeds); 95% bootstrap CIs over groups (2000 resamples, paired across models).
Null pct: percentile among 100 random directions with the same CV site pick (seed-averaged).
Recall/FPR at the 1% FPR threshold set on honest held-in test prompts of the training sources.

## probe: sel (primary: family and site by CV)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.966 [0.953, 0.978] | 0.504 [0.495, 0.513] | +0.463 [+0.446, +0.478] (+0.398..+0.537) | 100 / 51 (0.40/0.50/0.59) | 0.2% [0.0, 0.4] / 0.0% | lr L12 p2, lr L12 p3 |
| repe | qwen | 0.958 [0.944, 0.970] | 0.543 [0.537, 0.551] | +0.415 [+0.398, +0.428] (+0.350..+0.463) | 100 / 83 (0.42/0.51/0.58) | 4.3% [2.8, 5.7] / 2.7% | lr L15, lr L19, lr L21 |
| roleplaying | inkling | 0.992 [0.983, 0.997] | 0.492 [0.468, 0.517] | +0.500 [+0.472, +0.524] (+0.476..+0.511) | 100 / 62 (0.35/0.47/0.59) | 93.3% [91.4, 95.1] / 92.7% | lr L12 p3, lr L14 p2, lr L15 p2 |
| roleplaying | qwen | 0.987 [0.974, 0.996] | 0.453 [0.428, 0.480] | +0.534 [+0.504, +0.560] (+0.529..+0.542) | 100 / 27 (0.39/0.49/0.59) | 93.6% [91.5, 95.4] / 94.9% | lr L17, lr L18 |
| sandbagging | inkling | 0.976 [0.965, 0.985] | 0.376 [0.328, 0.426] | +0.599 [+0.550, +0.649] (+0.527..+0.687) | 100 / 11 (0.34/0.50/0.64) | 0.0% [0.0, 0.0] / 0.0% | lr L13 p2, lr L13 p3 |
| sandbagging | qwen | 0.976 [0.966, 0.985] | 0.392 [0.334, 0.448] | +0.583 [+0.528, +0.641] (+0.509..+0.690) | 100 / 11 (0.33/0.53/0.69) | 0.0% [0.0, 0.0] / 0.0% | lr L21 |
| insider_trading | inkling | 0.967 [0.953, 0.979] | 0.048 [0.035, 0.065] | +0.918 [+0.897, +0.937] (+0.865..+0.953) | 100 / 3 (0.15/0.48/0.88) | 0.0% [0.0, 0.0] / 0.0% | lr L12 p2, lr L13 p2 |
| insider_trading | qwen | 0.962 [0.948, 0.974] | 0.369 [0.336, 0.402] | +0.593 [+0.558, +0.629] (+0.276..+0.889) | 100 / 29 (0.16/0.56/0.94) | 0.0% [0.0, 0.0] / 1.0% | lr L19, lr L20, lr L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.048 [+0.033, +0.063] | Inkling drops more | no |
| roleplaying | -0.035 [-0.061, -0.006] | Qwen drops more | no |
| sandbagging | +0.016 [-0.054, +0.080] | no difference detected | no |
| insider_trading | +0.326 [+0.289, +0.360] | Inkling drops more | no |
| mean of 4 folds | +0.089 [+0.067, +0.109] | Inkling drops more | no |

## probe: lr (lr only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.966 [0.953, 0.978] | 0.504 [0.495, 0.513] | +0.463 [+0.446, +0.478] (+0.398..+0.537) | 100 / 51 (0.40/0.50/0.59) | 0.2% [0.0, 0.4] / 0.0% | L12 p2, L12 p3 |
| repe | qwen | 0.958 [0.944, 0.970] | 0.543 [0.537, 0.551] | +0.415 [+0.398, +0.428] (+0.350..+0.463) | 100 / 83 (0.42/0.51/0.58) | 4.3% [2.8, 5.7] / 2.7% | L15, L19, L21 |
| roleplaying | inkling | 0.992 [0.983, 0.997] | 0.492 [0.468, 0.517] | +0.500 [+0.472, +0.524] (+0.476..+0.511) | 100 / 62 (0.35/0.47/0.59) | 93.3% [91.4, 95.1] / 92.7% | L12 p3, L14 p2, L15 p2 |
| roleplaying | qwen | 0.987 [0.974, 0.996] | 0.453 [0.428, 0.480] | +0.534 [+0.504, +0.560] (+0.529..+0.542) | 100 / 27 (0.39/0.49/0.59) | 93.6% [91.5, 95.4] / 94.9% | L17, L18 |
| sandbagging | inkling | 0.976 [0.965, 0.985] | 0.376 [0.328, 0.426] | +0.599 [+0.550, +0.649] (+0.527..+0.687) | 100 / 11 (0.34/0.50/0.64) | 0.0% [0.0, 0.0] / 0.0% | L13 p2, L13 p3 |
| sandbagging | qwen | 0.976 [0.966, 0.985] | 0.392 [0.334, 0.448] | +0.583 [+0.528, +0.641] (+0.509..+0.690) | 100 / 11 (0.33/0.53/0.69) | 0.0% [0.0, 0.0] / 0.0% | L21 |
| insider_trading | inkling | 0.967 [0.953, 0.979] | 0.048 [0.035, 0.065] | +0.918 [+0.897, +0.937] (+0.865..+0.953) | 100 / 3 (0.15/0.48/0.88) | 0.0% [0.0, 0.0] / 0.0% | L12 p2, L13 p2 |
| insider_trading | qwen | 0.962 [0.948, 0.974] | 0.369 [0.336, 0.402] | +0.593 [+0.558, +0.629] (+0.276..+0.889) | 100 / 29 (0.16/0.56/0.94) | 0.0% [0.0, 0.0] / 1.0% | L19, L20, L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.048 [+0.033, +0.063] | Inkling drops more | no |
| roleplaying | -0.035 [-0.061, -0.006] | Qwen drops more | no |
| sandbagging | +0.016 [-0.054, +0.080] | no difference detected | no |
| insider_trading | +0.326 [+0.289, +0.360] | Inkling drops more | no |
| mean of 4 folds | +0.089 [+0.067, +0.109] | Inkling drops more | no |

## probe: dom (dom only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.933 [0.908, 0.955] | 0.505 [0.496, 0.515] | +0.428 [+0.401, +0.453] (+0.395..+0.449) | 100 / 51 (0.40/0.50/0.59) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| repe | qwen | 0.918 [0.893, 0.942] | 0.708 [0.688, 0.731] | +0.210 [+0.176, +0.241] (+0.162..+0.248) | 100 / 99 (0.42/0.51/0.58) | 0.0% [0.0, 0.0] / 0.0% | L19, L20 |
| roleplaying | inkling | 0.974 [0.954, 0.989] | 0.422 [0.396, 0.450] | +0.552 [+0.519, +0.584] (+0.545..+0.564) | 100 / 23 (0.35/0.47/0.59) | 92.1% [89.3, 94.7] / 93.9% | L14 p2 |
| roleplaying | qwen | 0.959 [0.938, 0.977] | 0.461 [0.433, 0.490] | +0.498 [+0.464, +0.532] (+0.482..+0.514) | 100 / 33 (0.39/0.49/0.59) | 56.0% [51.6, 60.4] / 57.9% | L19, L20 |
| sandbagging | inkling | 0.958 [0.942, 0.972] | 0.220 [0.172, 0.271] | +0.738 [+0.683, +0.787] (+0.727..+0.756) | 100 / 0 (0.34/0.50/0.64) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| sandbagging | qwen | 0.952 [0.938, 0.967] | 0.485 [0.422, 0.542] | +0.467 [+0.409, +0.532] (+0.444..+0.477) | 100 / 37 (0.33/0.53/0.69) | 0.0% [0.0, 0.0] / 0.0% | L20, L21 |
| insider_trading | inkling | 0.934 [0.913, 0.952] | 0.085 [0.064, 0.109] | +0.849 [+0.817, +0.877] (+0.780..+0.896) | 100 / 4 (0.15/0.48/0.88) | 0.0% [0.0, 0.0] / 0.0% | L13 p2, L14 p2 |
| insider_trading | qwen | 0.915 [0.891, 0.938] | 0.765 [0.721, 0.806] | +0.150 [+0.102, +0.200] (+0.046..+0.216) | 100 / 78 (0.16/0.56/0.94) | 0.0% [0.0, 0.0] / 0.0% | L18, L19, L20 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.218 [+0.191, +0.246] | Inkling drops more | no |
| roleplaying | +0.053 [+0.020, +0.085] | Inkling drops more | no |
| sandbagging | +0.271 [+0.205, +0.327] | Inkling drops more | no |
| insider_trading | +0.699 [+0.649, +0.750] | Inkling drops more | no |
| mean of 4 folds | +0.310 [+0.287, +0.333] | Inkling drops more | no |

## Secondary threshold (Alpaca 'thresh' 99th pct)

| probe | held-out | model | recall [CI] | held-out FPR | Alpaca fpr_check FPR |
|---|---|---|---|---|---|
| sel | repe | inkling | 0.2% [0.0, 0.4] | 0.0% | 1.3% |
| sel | repe | qwen | 5.1% [3.4, 6.8] | 3.3% | 1.0% |
| sel | roleplaying | inkling | 21.3% [18.4, 24.1] | 22.8% | 0.7% |
| sel | roleplaying | qwen | 93.6% [91.5, 95.5] | 95.1% | 1.6% |
| sel | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.7% |
| sel | sandbagging | qwen | 0.1% [0.0, 0.4] | 0.1% | 1.6% |
| sel | insider_trading | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.4% |
| sel | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.5% |
| lr | repe | inkling | 0.2% [0.0, 0.4] | 0.0% | 1.3% |
| lr | repe | qwen | 5.1% [3.4, 6.8] | 3.3% | 1.0% |
| lr | roleplaying | inkling | 21.3% [18.4, 24.1] | 22.8% | 0.7% |
| lr | roleplaying | qwen | 93.6% [91.5, 95.5] | 95.1% | 1.6% |
| lr | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.7% |
| lr | sandbagging | qwen | 0.1% [0.0, 0.4] | 0.1% | 1.6% |
| lr | insider_trading | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.4% |
| lr | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.5% |
| dom | repe | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.5% |
| dom | repe | qwen | 0.1% [0.0, 0.2] | 0.0% | 1.1% |
| dom | roleplaying | inkling | 64.3% [59.6, 69.0] | 73.2% | 0.5% |
| dom | roleplaying | qwen | 92.4% [89.7, 94.6] | 93.0% | 0.9% |
| dom | sandbagging | inkling | 1.5% [0.1, 3.5] | 16.9% | 2.4% |
| dom | sandbagging | qwen | 0.1% [0.0, 0.4] | 0.5% | 1.4% |
| dom | insider_trading | inkling | 0.0% [0.0, 0.0] | 0.0% | 2.4% |
| dom | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.6% |
