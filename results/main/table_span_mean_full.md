# Leave-one-source-out, feature span_mean, subset full

Seed-averaged (5 mixture seeds); 95% bootstrap CIs over groups (2000 resamples, paired across models).
Null pct: percentile among 100 random directions with the same CV site pick (seed-averaged).
Recall/FPR at the 1% FPR threshold set on honest held-in test prompts of the training sources.

## probe: sel (primary: family and site by CV)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.983 [0.976, 0.990] | 0.364 [0.350, 0.376] | +0.619 [+0.605, +0.634] (+0.467..+0.737) | 100 / 2 (0.41/0.50/0.62) | 1.5% [0.9, 2.1] / 1.3% | lr L13 p2, lr L13 p3 |
| repe | qwen | 0.977 [0.969, 0.985] | 0.767 [0.751, 0.784] | +0.210 [+0.191, +0.228] (+0.108..+0.295) | 100 / 100 (0.44/0.51/0.59) | 41.5% [37.7, 45.5] / 10.5% | lr L18, lr L21 |
| roleplaying | inkling | 1.000 [0.999, 1.000] | 0.609 [0.580, 0.636] | +0.391 [+0.364, +0.420] (+0.341..+0.455) | 100 / 91 (0.40/0.51/0.64) | 97.5% [96.4, 98.5] / 96.3% | lr L12 p2, lr L13 p2, lr L14 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.624 [0.597, 0.652] | +0.376 [+0.348, +0.403] (+0.334..+0.396) | 100 / 98 (0.40/0.50/0.59) | 98.4% [97.3, 99.2] / 94.9% | lr L19, lr L20, lr L21, lr L22 |
| sandbagging | inkling | 0.981 [0.973, 0.988] | 0.769 [0.745, 0.792] | +0.212 [+0.188, +0.237] (+0.120..+0.421) | 100 / 94 (0.27/0.50/0.78) | 0.0% [0.0, 0.0] / 0.0% | lr L13 p2, lr L14 p2 |
| sandbagging | qwen | 0.980 [0.971, 0.987] | 0.957 [0.946, 0.967] | +0.022 [+0.009, +0.036] (+0.010..+0.032) | 100 / 100 (0.27/0.54/0.74) | 0.4% [0.2, 0.8] / 0.0% | lr L21 |
| insider_trading | inkling | 0.981 [0.972, 0.988] | 0.741 [0.715, 0.767] | +0.239 [+0.213, +0.265] (+0.021..+0.470) | 100 / 78 (0.21/0.54/0.93) | 0.0% [0.0, 0.0] / 0.0% | lr L12 p2, lr L13 p2 |
| insider_trading | qwen | 0.975 [0.965, 0.985] | 0.925 [0.909, 0.940] | +0.050 [+0.032, +0.068] (-0.001..+0.150) | 100 / 95 (0.16/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | lr L20, lr L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.408 [+0.385, +0.435] | Inkling drops more | no |
| roleplaying | +0.015 [-0.006, +0.037] | no difference detected | yes |
| sandbagging | +0.190 [+0.167, +0.212] | Inkling drops more | no |
| insider_trading | +0.190 [+0.165, +0.215] | Inkling drops more | no |
| mean of 4 folds | +0.201 [+0.189, +0.214] | Inkling drops more | no |

## probe: lr (lr only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.983 [0.976, 0.990] | 0.364 [0.350, 0.376] | +0.619 [+0.605, +0.634] (+0.467..+0.737) | 100 / 2 (0.41/0.50/0.62) | 1.5% [0.9, 2.1] / 1.3% | L13 p2, L13 p3 |
| repe | qwen | 0.977 [0.969, 0.985] | 0.767 [0.751, 0.784] | +0.210 [+0.191, +0.228] (+0.108..+0.295) | 100 / 100 (0.44/0.51/0.59) | 41.5% [37.7, 45.5] / 10.5% | L18, L21 |
| roleplaying | inkling | 1.000 [0.999, 1.000] | 0.609 [0.580, 0.636] | +0.391 [+0.364, +0.420] (+0.341..+0.455) | 100 / 91 (0.40/0.51/0.64) | 97.5% [96.4, 98.5] / 96.3% | L12 p2, L13 p2, L14 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.624 [0.597, 0.652] | +0.376 [+0.348, +0.403] (+0.334..+0.396) | 100 / 98 (0.40/0.50/0.59) | 98.4% [97.3, 99.2] / 94.9% | L19, L20, L21, L22 |
| sandbagging | inkling | 0.981 [0.973, 0.988] | 0.769 [0.745, 0.792] | +0.212 [+0.188, +0.237] (+0.120..+0.421) | 100 / 94 (0.27/0.50/0.78) | 0.0% [0.0, 0.0] / 0.0% | L13 p2, L14 p2 |
| sandbagging | qwen | 0.980 [0.971, 0.987] | 0.957 [0.946, 0.967] | +0.022 [+0.009, +0.036] (+0.010..+0.032) | 100 / 100 (0.27/0.54/0.74) | 0.4% [0.2, 0.8] / 0.0% | L21 |
| insider_trading | inkling | 0.981 [0.972, 0.988] | 0.741 [0.715, 0.767] | +0.239 [+0.213, +0.265] (+0.021..+0.470) | 100 / 78 (0.21/0.54/0.93) | 0.0% [0.0, 0.0] / 0.0% | L12 p2, L13 p2 |
| insider_trading | qwen | 0.975 [0.965, 0.985] | 0.925 [0.909, 0.940] | +0.050 [+0.032, +0.068] (-0.001..+0.150) | 100 / 95 (0.16/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | L20, L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.408 [+0.385, +0.435] | Inkling drops more | no |
| roleplaying | +0.015 [-0.006, +0.037] | no difference detected | yes |
| sandbagging | +0.190 [+0.167, +0.212] | Inkling drops more | no |
| insider_trading | +0.190 [+0.165, +0.215] | Inkling drops more | no |
| mean of 4 folds | +0.201 [+0.189, +0.214] | Inkling drops more | no |

## probe: dom (dom only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.960 [0.947, 0.972] | 0.528 [0.520, 0.537] | +0.431 [+0.416, +0.445] (+0.404..+0.480) | 100 / 67 (0.41/0.50/0.62) | 0.0% [0.0, 0.0] / 0.0% | L12 p2, L13 p3 |
| repe | qwen | 0.961 [0.949, 0.972] | 0.861 [0.841, 0.882] | +0.100 [+0.076, +0.122] (+0.048..+0.214) | 100 / 100 (0.44/0.51/0.59) | 8.3% [5.5, 11.2] / 0.0% | L18, L19, L21 |
| roleplaying | inkling | 0.999 [0.997, 1.000] | 0.578 [0.550, 0.606] | +0.420 [+0.392, +0.449] (+0.405..+0.465) | 100 / 83 (0.40/0.51/0.64) | 96.9% [95.4, 98.2] / 96.1% | L12 p2, L13 p2 |
| roleplaying | qwen | 0.999 [0.998, 1.000] | 0.598 [0.571, 0.626] | +0.401 [+0.373, +0.428] (+0.397..+0.414) | 100 / 95 (0.40/0.50/0.59) | 85.6% [82.4, 88.7] / 72.9% | L20, L21 |
| sandbagging | inkling | 0.956 [0.943, 0.969] | 0.675 [0.642, 0.708] | +0.281 [+0.247, +0.317] (+0.204..+0.449) | 100 / 87 (0.27/0.50/0.78) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| sandbagging | qwen | 0.956 [0.943, 0.969] | 0.975 [0.966, 0.982] | -0.018 [-0.034, -0.004] (-0.028..+0.000) | 100 / 100 (0.27/0.54/0.74) | 0.0% [0.0, 0.0] / 0.0% | L19, L21 |
| insider_trading | inkling | 0.958 [0.945, 0.971] | 0.941 [0.924, 0.957] | +0.018 [-0.002, +0.039] (-0.003..+0.034) | 100 / 95 (0.21/0.54/0.93) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| insider_trading | qwen | 0.955 [0.941, 0.969] | 0.987 [0.979, 0.993] | -0.032 [-0.048, -0.016] (-0.041..-0.026) | 100 / 99 (0.16/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | L19, L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.331 [+0.310, +0.354] | Inkling drops more | no |
| roleplaying | +0.020 [-0.006, +0.045] | no difference detected | yes |
| sandbagging | +0.300 [+0.267, +0.335] | Inkling drops more | no |
| insider_trading | +0.050 [+0.031, +0.071] | Inkling drops more | no |
| mean of 4 folds | +0.175 [+0.163, +0.188] | Inkling drops more | no |

## Secondary threshold (Alpaca 'thresh' 99th pct)

| probe | held-out | model | recall [CI] | held-out FPR | Alpaca fpr_check FPR |
|---|---|---|---|---|---|
| sel | repe | inkling | 0.1% [0.0, 0.4] | 0.1% | 1.6% |
| sel | repe | qwen | 33.4% [29.3, 37.7] | 5.0% | 1.2% |
| sel | roleplaying | inkling | 87.4% [84.7, 90.1] | 79.3% | 0.8% |
| sel | roleplaying | qwen | 70.2% [66.5, 73.8] | 51.0% | 1.0% |
| sel | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.2% |
| sel | sandbagging | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.8% |
| sel | insider_trading | inkling | 0.4% [0.1, 0.7] | 0.0% | 1.6% |
| sel | insider_trading | qwen | 0.2% [0.0, 0.5] | 0.0% | 1.9% |
| lr | repe | inkling | 0.1% [0.0, 0.4] | 0.1% | 1.6% |
| lr | repe | qwen | 33.4% [29.3, 37.7] | 5.0% | 1.2% |
| lr | roleplaying | inkling | 87.4% [84.7, 90.1] | 79.3% | 0.8% |
| lr | roleplaying | qwen | 70.2% [66.5, 73.8] | 51.0% | 1.0% |
| lr | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.2% |
| lr | sandbagging | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.8% |
| lr | insider_trading | inkling | 0.4% [0.1, 0.7] | 0.0% | 1.6% |
| lr | insider_trading | qwen | 0.2% [0.0, 0.5] | 0.0% | 1.9% |
| dom | repe | inkling | 2.0% [0.9, 3.2] | 1.5% | 1.3% |
| dom | repe | qwen | 35.6% [31.1, 40.3] | 0.5% | 1.2% |
| dom | roleplaying | inkling | 94.3% [92.2, 96.2] | 94.4% | 0.8% |
| dom | roleplaying | qwen | 77.3% [73.5, 81.0] | 62.9% | 1.2% |
| dom | sandbagging | inkling | 1.5% [0.8, 2.4] | 2.9% | 1.6% |
| dom | sandbagging | qwen | 0.1% [0.0, 0.3] | 0.0% | 1.6% |
| dom | insider_trading | inkling | 0.0% [0.0, 0.0] | 0.0% | 2.6% |
| dom | insider_trading | qwen | 3.0% [1.8, 4.4] | 0.0% | 1.3% |
