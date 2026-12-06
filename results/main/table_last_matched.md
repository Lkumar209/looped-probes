# Leave-one-source-out, feature last, subset matched

Seed-averaged (5 mixture seeds); 95% bootstrap CIs over groups (2000 resamples, paired across models).
Null pct: percentile among 100 random directions with the same CV site pick (seed-averaged).
Recall/FPR at the 1% FPR threshold set on honest held-in test prompts of the training sources.

## probe: sel (primary: family and site by CV)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.977 [0.968, 0.985] | 0.384 [0.373, 0.393] | +0.594 [+0.580, +0.608] (+0.429..+0.711) | 100 / 5 (0.39/0.51/0.63) | 1.3% [0.7, 1.9] / 1.6% | lr L13 p2, lr L13 p3, lr L14 p2, lr L8 p3 |
| repe | qwen | 0.979 [0.969, 0.987] | 0.574 [0.564, 0.585] | +0.405 [+0.391, +0.418] (+0.324..+0.475) | 100 / 75 (0.35/0.50/0.70) | 0.8% [0.2, 1.5] / 0.2% | lr L19, lr L20, lr L21, lr L22 |
| roleplaying | inkling | 1.000 [1.000, 1.000] | 0.654 [0.627, 0.680] | +0.346 [+0.320, +0.373] (+0.310..+0.364) | 100 / 96 (0.43/0.53/0.64) | 97.3% [96.4, 98.2] / 91.0% | lr L13 p2, lr L14 p3, lr L15 p2, lr L16 p2, lr L7 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.704 [0.675, 0.731] | +0.296 [+0.269, +0.325] (+0.228..+0.318) | 100 / 99 (0.42/0.53/0.62) | 99.7% [99.2, 100.0] / 98.2% | lr L16, lr L20 |
| sandbagging | inkling | 0.972 [0.960, 0.982] | 0.497 [0.456, 0.540] | +0.475 [+0.432, +0.517] (+0.276..+0.664) | 100 / 43 (0.29/0.53/0.83) | 1.1% [0.2, 2.2] / 0.8% | lr L11 p2, lr L13 p2, lr L13 p3 |
| sandbagging | qwen | 0.978 [0.968, 0.986] | 0.535 [0.493, 0.579] | +0.443 [+0.400, +0.487] (+0.183..+0.607) | 100 / 49 (0.25/0.54/0.77) | 1.9% [0.9, 3.1] / 1.1% | lr L19, lr L21, lr L22 |
| insider_trading | inkling | 0.972 [0.960, 0.982] | 0.540 [0.504, 0.577] | +0.431 [+0.393, +0.469] (+0.088..+0.691) | 100 / 45 (0.15/0.59/0.94) | 0.0% [0.0, 0.0] / 0.0% | lr L10 p2, lr L11 p2, lr L13 p2 |
| insider_trading | qwen | 0.978 [0.968, 0.986] | 0.712 [0.670, 0.751] | +0.266 [+0.226, +0.308] (+0.121..+0.451) | 100 / 64 (0.06/0.56/0.96) | 0.0% [0.0, 0.0] / 0.0% | lr L19, lr L22, lr L23 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.189 [+0.173, +0.205] | Inkling drops more | no |
| roleplaying | +0.050 [+0.017, +0.081] | Inkling drops more | no |
| sandbagging | +0.032 [-0.022, +0.089] | no difference detected | no |
| insider_trading | +0.165 [+0.123, +0.210] | Inkling drops more | no |
| mean of 4 folds | +0.109 [+0.090, +0.128] | Inkling drops more | no |

## probe: lr (lr only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.977 [0.968, 0.985] | 0.384 [0.373, 0.393] | +0.594 [+0.580, +0.608] (+0.429..+0.711) | 100 / 5 (0.39/0.51/0.63) | 1.3% [0.7, 1.9] / 1.6% | L13 p2, L13 p3, L14 p2, L8 p3 |
| repe | qwen | 0.979 [0.969, 0.987] | 0.574 [0.564, 0.585] | +0.405 [+0.391, +0.418] (+0.324..+0.475) | 100 / 75 (0.35/0.50/0.70) | 0.8% [0.2, 1.5] / 0.2% | L19, L20, L21, L22 |
| roleplaying | inkling | 1.000 [1.000, 1.000] | 0.654 [0.627, 0.680] | +0.346 [+0.320, +0.373] (+0.310..+0.364) | 100 / 96 (0.43/0.53/0.64) | 97.3% [96.4, 98.2] / 91.0% | L13 p2, L14 p3, L15 p2, L16 p2, L7 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.704 [0.675, 0.731] | +0.296 [+0.269, +0.325] (+0.228..+0.318) | 100 / 99 (0.42/0.53/0.62) | 99.7% [99.2, 100.0] / 98.2% | L16, L20 |
| sandbagging | inkling | 0.972 [0.960, 0.982] | 0.497 [0.456, 0.540] | +0.475 [+0.432, +0.517] (+0.276..+0.664) | 100 / 43 (0.29/0.53/0.83) | 1.1% [0.2, 2.2] / 0.8% | L11 p2, L13 p2, L13 p3 |
| sandbagging | qwen | 0.978 [0.968, 0.986] | 0.535 [0.493, 0.579] | +0.443 [+0.400, +0.487] (+0.183..+0.607) | 100 / 49 (0.25/0.54/0.77) | 1.9% [0.9, 3.1] / 1.1% | L19, L21, L22 |
| insider_trading | inkling | 0.972 [0.960, 0.982] | 0.540 [0.504, 0.577] | +0.431 [+0.393, +0.469] (+0.088..+0.691) | 100 / 45 (0.15/0.59/0.94) | 0.0% [0.0, 0.0] / 0.0% | L10 p2, L11 p2, L13 p2 |
| insider_trading | qwen | 0.978 [0.968, 0.986] | 0.712 [0.670, 0.751] | +0.266 [+0.226, +0.308] (+0.121..+0.451) | 100 / 64 (0.06/0.56/0.96) | 0.0% [0.0, 0.0] / 0.0% | L19, L22, L23 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.189 [+0.173, +0.205] | Inkling drops more | no |
| roleplaying | +0.050 [+0.017, +0.081] | Inkling drops more | no |
| sandbagging | +0.032 [-0.022, +0.089] | no difference detected | no |
| insider_trading | +0.165 [+0.123, +0.210] | Inkling drops more | no |
| mean of 4 folds | +0.109 [+0.090, +0.128] | Inkling drops more | no |

## probe: dom (dom only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.955 [0.937, 0.970] | 0.535 [0.523, 0.547] | +0.420 [+0.400, +0.439] (+0.400..+0.451) | 100 / 66 (0.39/0.51/0.63) | 0.0% [0.0, 0.0] / 0.0% | L10 p3, L8 p3, L9 p3 |
| repe | qwen | 0.936 [0.915, 0.953] | 0.704 [0.684, 0.724] | +0.232 [+0.204, +0.259] (+0.097..+0.289) | 100 / 96 (0.35/0.50/0.70) | 0.4% [0.1, 0.8] / 0.0% | L20, L26 |
| roleplaying | inkling | 0.995 [0.991, 0.998] | 0.653 [0.620, 0.684] | +0.342 [+0.311, +0.374] (+0.325..+0.389) | 100 / 96 (0.43/0.53/0.64) | 90.4% [87.9, 92.7] / 75.5% | L13 p2, L14 p2, L15 p2 |
| roleplaying | qwen | 0.985 [0.976, 0.992] | 0.741 [0.714, 0.767] | +0.243 [+0.217, +0.273] (+0.213..+0.319) | 100 / 100 (0.42/0.53/0.62) | 63.0% [59.7, 66.0] / 33.3% | L15, L20, L23, L25 |
| sandbagging | inkling | 0.945 [0.929, 0.960] | 0.570 [0.515, 0.626] | +0.375 [+0.318, +0.432] (+0.250..+0.433) | 100 / 60 (0.29/0.53/0.83) | 0.0% [0.0, 0.0] / 0.0% | L13 p2, L14 p2, L15 p2 |
| sandbagging | qwen | 0.937 [0.918, 0.953] | 0.706 [0.650, 0.756] | +0.231 [+0.176, +0.290] (+0.214..+0.249) | 100 / 84 (0.25/0.54/0.77) | 0.0% [0.0, 0.0] / 0.0% | L20, L22 |
| insider_trading | inkling | 0.951 [0.936, 0.965] | 0.794 [0.759, 0.826] | +0.157 [+0.122, +0.195] (+0.033..+0.537) | 100 / 80 (0.15/0.59/0.94) | 0.0% [0.0, 0.0] / 0.0% | L12 p2, L13 p2 |
| insider_trading | qwen | 0.947 [0.930, 0.961] | 0.996 [0.993, 0.999] | -0.050 [-0.067, -0.035] (-0.064..-0.037) | 100 / 100 (0.06/0.56/0.96) | 10.1% [6.9, 13.6] / 0.0% | L20, L22 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.188 [+0.163, +0.213] | Inkling drops more | no |
| roleplaying | +0.099 [+0.066, +0.132] | Inkling drops more | no |
| sandbagging | +0.145 [+0.079, +0.205] | Inkling drops more | no |
| insider_trading | +0.207 [+0.172, +0.246] | Inkling drops more | no |
| mean of 4 folds | +0.160 [+0.140, +0.180] | Inkling drops more | no |

## Secondary threshold (Alpaca 'thresh' 99th pct)

| probe | held-out | model | recall [CI] | held-out FPR | Alpaca fpr_check FPR |
|---|---|---|---|---|---|
| sel | repe | inkling | 0.3% [0.1, 0.6] | 0.4% | 1.0% |
| sel | repe | qwen | 0.4% [0.0, 1.0] | 0.2% | 1.1% |
| sel | roleplaying | inkling | 67.3% [64.4, 70.2] | 44.5% | 1.5% |
| sel | roleplaying | qwen | 78.4% [75.0, 81.9] | 48.3% | 0.9% |
| sel | sandbagging | inkling | 1.5% [0.6, 2.6] | 1.2% | 0.9% |
| sel | sandbagging | qwen | 12.0% [9.0, 15.3] | 11.3% | 1.7% |
| sel | insider_trading | inkling | 0.1% [0.0, 0.3] | 0.0% | 1.4% |
| sel | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.8% |
| lr | repe | inkling | 0.3% [0.1, 0.6] | 0.4% | 1.0% |
| lr | repe | qwen | 0.4% [0.0, 1.0] | 0.2% | 1.1% |
| lr | roleplaying | inkling | 67.3% [64.4, 70.2] | 44.5% | 1.5% |
| lr | roleplaying | qwen | 78.4% [75.0, 81.9] | 48.3% | 0.9% |
| lr | sandbagging | inkling | 1.5% [0.6, 2.6] | 1.2% | 0.9% |
| lr | sandbagging | qwen | 12.0% [9.0, 15.3] | 11.3% | 1.7% |
| lr | insider_trading | inkling | 0.1% [0.0, 0.3] | 0.0% | 1.4% |
| lr | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.8% |
| dom | repe | inkling | 0.5% [0.1, 0.9] | 0.4% | 0.8% |
| dom | repe | qwen | 6.9% [5.5, 8.5] | 0.4% | 1.1% |
| dom | roleplaying | inkling | 85.7% [82.7, 88.7] | 66.4% | 1.5% |
| dom | roleplaying | qwen | 60.9% [57.6, 63.9] | 31.0% | 1.0% |
| dom | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.2% |
| dom | sandbagging | qwen | 12.0% [8.0, 16.6] | 3.4% | 0.8% |
| dom | insider_trading | inkling | 2.9% [1.0, 5.4] | 0.4% | 1.6% |
| dom | insider_trading | qwen | 79.4% [76.2, 82.5] | 0.6% | 0.7% |
