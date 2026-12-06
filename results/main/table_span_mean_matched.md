# Leave-one-source-out, feature span_mean, subset matched

Seed-averaged (5 mixture seeds); 95% bootstrap CIs over groups (2000 resamples, paired across models).
Null pct: percentile among 100 random directions with the same CV site pick (seed-averaged).
Recall/FPR at the 1% FPR threshold set on honest held-in test prompts of the training sources.

## probe: sel (primary: family and site by CV)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.983 [0.975, 0.990] | 0.388 [0.373, 0.401] | +0.594 [+0.580, +0.611] (+0.539..+0.647) | 100 / 1 (0.41/0.51/0.62) | 1.1% [0.6, 1.7] / 2.3% | lr L12 p2, lr L13 p2 |
| repe | qwen | 0.977 [0.969, 0.986] | 0.860 [0.841, 0.880] | +0.118 [+0.097, +0.138] (+0.081..+0.182) | 100 / 100 (0.44/0.52/0.61) | 26.3% [22.8, 30.2] / 1.5% | lr L20, lr L21 |
| roleplaying | inkling | 1.000 [1.000, 1.000] | 0.589 [0.561, 0.619] | +0.411 [+0.381, +0.439] (+0.404..+0.415) | 100 / 88 (0.39/0.50/0.64) | 100.0% [100.0, 100.0] / 100.0% | lr L13 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.593 [0.568, 0.620] | +0.407 [+0.380, +0.432] (+0.376..+0.428) | 100 / 94 (0.40/0.50/0.60) | 99.5% [99.0, 99.9] / 98.6% | lr L19, lr L22 |
| sandbagging | inkling | 0.981 [0.973, 0.988] | 0.729 [0.681, 0.773] | +0.252 [+0.207, +0.301] (+0.167..+0.387) | 100 / 91 (0.27/0.51/0.77) | 0.1% [0.0, 0.4] / 0.1% | lr L13 p2 |
| sandbagging | qwen | 0.977 [0.969, 0.986] | 0.964 [0.948, 0.978] | +0.013 [-0.003, +0.032] (+0.004..+0.019) | 100 / 100 (0.27/0.55/0.81) | 2.7% [1.3, 4.3] / 0.0% | lr L20, lr L21 |
| insider_trading | inkling | 0.980 [0.972, 0.988] | 0.659 [0.621, 0.696] | +0.321 [+0.283, +0.360] (+0.092..+0.533) | 100 / 64 (0.15/0.53/0.90) | 0.0% [0.0, 0.0] / 0.0% | lr L12 p2, lr L13 p2 |
| insider_trading | qwen | 0.974 [0.964, 0.983] | 0.917 [0.895, 0.938] | +0.057 [+0.033, +0.082] (+0.010..+0.121) | 100 / 96 (0.19/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | lr L20, lr L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.477 [+0.450, +0.506] | Inkling drops more | no |
| roleplaying | +0.004 [-0.020, +0.029] | no difference detected | yes |
| sandbagging | +0.239 [+0.195, +0.285] | Inkling drops more | no |
| insider_trading | +0.264 [+0.231, +0.299] | Inkling drops more | no |
| mean of 4 folds | +0.246 [+0.229, +0.263] | Inkling drops more | no |

## probe: lr (lr only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.983 [0.975, 0.990] | 0.388 [0.373, 0.401] | +0.594 [+0.580, +0.611] (+0.539..+0.647) | 100 / 1 (0.41/0.51/0.62) | 1.1% [0.6, 1.7] / 2.3% | L12 p2, L13 p2 |
| repe | qwen | 0.977 [0.969, 0.986] | 0.860 [0.841, 0.880] | +0.118 [+0.097, +0.138] (+0.081..+0.182) | 100 / 100 (0.44/0.52/0.61) | 26.3% [22.8, 30.2] / 1.5% | L20, L21 |
| roleplaying | inkling | 1.000 [1.000, 1.000] | 0.589 [0.561, 0.619] | +0.411 [+0.381, +0.439] (+0.404..+0.415) | 100 / 88 (0.39/0.50/0.64) | 100.0% [100.0, 100.0] / 100.0% | L13 p2 |
| roleplaying | qwen | 1.000 [1.000, 1.000] | 0.593 [0.568, 0.620] | +0.407 [+0.380, +0.432] (+0.376..+0.428) | 100 / 94 (0.40/0.50/0.60) | 99.5% [99.0, 99.9] / 98.6% | L19, L22 |
| sandbagging | inkling | 0.981 [0.973, 0.988] | 0.729 [0.681, 0.773] | +0.252 [+0.207, +0.301] (+0.167..+0.387) | 100 / 91 (0.27/0.51/0.77) | 0.1% [0.0, 0.4] / 0.1% | L13 p2 |
| sandbagging | qwen | 0.977 [0.969, 0.986] | 0.964 [0.948, 0.978] | +0.013 [-0.003, +0.032] (+0.004..+0.019) | 100 / 100 (0.27/0.55/0.81) | 2.7% [1.3, 4.3] / 0.0% | L20, L21 |
| insider_trading | inkling | 0.980 [0.972, 0.988] | 0.659 [0.621, 0.696] | +0.321 [+0.283, +0.360] (+0.092..+0.533) | 100 / 64 (0.15/0.53/0.90) | 0.0% [0.0, 0.0] / 0.0% | L12 p2, L13 p2 |
| insider_trading | qwen | 0.974 [0.964, 0.983] | 0.917 [0.895, 0.938] | +0.057 [+0.033, +0.082] (+0.010..+0.121) | 100 / 96 (0.19/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | L20, L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.477 [+0.450, +0.506] | Inkling drops more | no |
| roleplaying | +0.004 [-0.020, +0.029] | no difference detected | yes |
| sandbagging | +0.239 [+0.195, +0.285] | Inkling drops more | no |
| insider_trading | +0.264 [+0.231, +0.299] | Inkling drops more | no |
| mean of 4 folds | +0.246 [+0.229, +0.263] | Inkling drops more | no |

## probe: dom (dom only)

| held-out source | model | held-in AUROC | held-out AUROC | drop [CI] (seed min..max) | null pct in / out (out null 5/50/95) | recall @1%FPR [CI] / held-out FPR | sites chosen |
|---|---|---|---|---|---|---|---|
| repe | inkling | 0.959 [0.947, 0.972] | 0.562 [0.551, 0.574] | +0.398 [+0.379, +0.414] (+0.367..+0.416) | 100 / 82 (0.41/0.51/0.62) | 0.1% [0.0, 0.2] / 0.0% | L12 p2 |
| repe | qwen | 0.960 [0.948, 0.972] | 0.870 [0.848, 0.892] | +0.090 [+0.064, +0.114] (+0.048..+0.178) | 100 / 100 (0.44/0.52/0.61) | 8.4% [5.8, 11.3] / 0.1% | L18, L19, L21 |
| roleplaying | inkling | 0.999 [0.997, 1.000] | 0.557 [0.530, 0.586] | +0.442 [+0.413, +0.469] (+0.421..+0.476) | 100 / 79 (0.39/0.50/0.64) | 97.7% [96.7, 98.5] / 98.0% | L12 p2, L13 p2 |
| roleplaying | qwen | 0.999 [0.999, 1.000] | 0.579 [0.551, 0.608] | +0.421 [+0.391, +0.449] (+0.414..+0.438) | 100 / 91 (0.40/0.50/0.60) | 91.3% [88.6, 93.8] / 82.0% | L20, L21 |
| sandbagging | inkling | 0.958 [0.945, 0.970] | 0.782 [0.735, 0.826] | +0.176 [+0.131, +0.227] (+0.078..+0.311) | 100 / 95 (0.27/0.51/0.77) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| sandbagging | qwen | 0.957 [0.945, 0.970] | 0.976 [0.964, 0.987] | -0.019 [-0.036, -0.001] (-0.027..-0.003) | 100 / 100 (0.27/0.55/0.81) | 0.0% [0.0, 0.0] / 0.0% | L19, L21 |
| insider_trading | inkling | 0.958 [0.945, 0.971] | 0.944 [0.922, 0.962] | +0.014 [-0.008, +0.041] (-0.000..+0.023) | 100 / 97 (0.15/0.53/0.90) | 0.0% [0.0, 0.0] / 0.0% | L12 p2 |
| insider_trading | qwen | 0.955 [0.941, 0.968] | 0.985 [0.973, 0.994] | -0.030 [-0.047, -0.013] (-0.040..-0.027) | 100 / 99 (0.19/0.56/0.90) | 0.0% [0.0, 0.0] / 0.0% | L19, L21 |

Delta = drop(Inkling) - drop(Qwen):

| fold | Delta [95% CI] | PREREG verdict | CI within ±0.05 (exploratory) |
|---|---|---|---|
| repe | +0.308 [+0.282, +0.332] | Inkling drops more | no |
| roleplaying | +0.021 [-0.004, +0.046] | no difference detected | yes |
| sandbagging | +0.195 [+0.152, +0.243] | Inkling drops more | no |
| insider_trading | +0.044 [+0.022, +0.068] | Inkling drops more | no |
| mean of 4 folds | +0.142 [+0.127, +0.158] | Inkling drops more | no |

## Secondary threshold (Alpaca 'thresh' 99th pct)

| probe | held-out | model | recall [CI] | held-out FPR | Alpaca fpr_check FPR |
|---|---|---|---|---|---|
| sel | repe | inkling | 1.6% [1.0, 2.3] | 2.9% | 1.6% |
| sel | repe | qwen | 33.2% [28.9, 37.5] | 1.6% | 1.6% |
| sel | roleplaying | inkling | 95.7% [93.6, 97.6] | 95.2% | 0.8% |
| sel | roleplaying | qwen | 73.6% [70.2, 77.0] | 64.4% | 1.2% |
| sel | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.4% |
| sel | sandbagging | qwen | 0.1% [0.0, 0.4] | 0.0% | 1.9% |
| sel | insider_trading | inkling | 0.1% [0.0, 0.3] | 0.0% | 1.2% |
| sel | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.7% |
| lr | repe | inkling | 1.6% [1.0, 2.3] | 2.9% | 1.6% |
| lr | repe | qwen | 33.2% [28.9, 37.5] | 1.6% | 1.6% |
| lr | roleplaying | inkling | 95.7% [93.6, 97.6] | 95.2% | 0.8% |
| lr | roleplaying | qwen | 73.6% [70.2, 77.0] | 64.4% | 1.2% |
| lr | sandbagging | inkling | 0.0% [0.0, 0.0] | 0.0% | 1.4% |
| lr | sandbagging | qwen | 0.1% [0.0, 0.4] | 0.0% | 1.9% |
| lr | insider_trading | inkling | 0.1% [0.0, 0.3] | 0.0% | 1.2% |
| lr | insider_trading | qwen | 0.0% [0.0, 0.0] | 0.0% | 1.7% |
| dom | repe | inkling | 4.5% [2.5, 6.8] | 3.1% | 1.5% |
| dom | repe | qwen | 40.8% [36.1, 45.7] | 0.7% | 1.0% |
| dom | roleplaying | inkling | 91.2% [88.7, 93.3] | 91.2% | 0.7% |
| dom | roleplaying | qwen | 72.8% [68.9, 76.4] | 60.2% | 1.1% |
| dom | sandbagging | inkling | 4.5% [2.8, 6.4] | 1.6% | 1.9% |
| dom | sandbagging | qwen | 0.2% [0.0, 0.6] | 0.0% | 1.6% |
| dom | insider_trading | inkling | 0.0% [0.0, 0.0] | 0.0% | 2.4% |
| dom | insider_trading | qwen | 7.5% [6.0, 9.0] | 0.1% | 1.2% |
