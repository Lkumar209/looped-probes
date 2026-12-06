## Inkling per-pass RepE transfer with bootstrap CIs on the null percentile

Each resample redraws roleplaying dev and test scenarios (separately), redoes the dev-based layer pick for the probe and for every null draw, and redraws the 100 null directions. 1000 resamples.

| feature | pass | RepE lr: AUROC [CI], null pct [CI] | RepE dom: AUROC [CI], null pct [CI] |
|---|---|---|---|
| span_mean | 1 | 0.618 [0.562, 0.650], 70th [29, 89] | 0.629 [0.580, 0.662], 79th [43, 92] |
| span_mean | 2 | 0.659 [0.598, 0.689], 75th [35, 90] | 0.603 [0.537, 0.634], 30th [7, 61] |
| span_mean | 3 | 0.596 [0.543, 0.634], 33th [10, 70] | 0.560 [0.479, 0.596], 13th [0, 41] |
| last | 1 | 0.606 [0.559, 0.663], 85th [53, 99] | 0.608 [0.553, 0.647], 85th [45, 98] |
| last | 2 | 0.627 [0.579, 0.661], 58th [34, 84] | 0.628 [0.573, 0.667], 60th [28, 86] |
| last | 3 | 0.552 [0.489, 0.596], 11th [1, 44] | 0.510 [0.438, 0.555], 1th [0, 22] |

## Paired differences between passes (same resamples)

| feature | probe | comparison | AUROC diff [95% CI] | share of resamples < 0 | null pct diff [95% CI] | share < 0 |
|---|---|---|---|---|---|---|
| span_mean | repe_lr | pass 3 - pass 1 | [-0.079, +0.041] | 0.79 | [-66, +16] | 0.92 |
| span_mean | repe_dom | pass 3 - pass 1 | [-0.149, -0.017] | 0.99 | [-87, -22] | 1.00 |
| span_mean | repe_lr | pass 3 - pass 2 | [-0.120, -0.002] | 0.98 | [-69, +9] | 0.95 |
| span_mean | repe_dom | pass 3 - pass 2 | [-0.122, +0.015] | 0.94 | [-51, +14] | 0.90 |
| span_mean | repe_lr | pass 2 - pass 1 | [-0.018, +0.104] | 0.06 | [-36, +48] | 0.42 |
| span_mean | repe_dom | pass 2 - pass 1 | [-0.090, +0.028] | 0.87 | [-71, +1] | 0.97 |
| last | repe_lr | pass 3 - pass 1 | [-0.140, +0.004] | 0.97 | [-94, -25] | 1.00 |
| last | repe_dom | pass 3 - pass 1 | [-0.182, -0.029] | 0.99 | [-97, -37] | 1.00 |
| last | repe_lr | pass 3 - pass 2 | [-0.141, -0.015] | 0.99 | [-71, -10] | 0.99 |
| last | repe_dom | pass 3 - pass 2 | [-0.198, -0.054] | 1.00 | [-83, -24] | 1.00 |
| last | repe_lr | pass 2 - pass 1 | [-0.059, +0.075] | 0.35 | [-56, +14] | 0.90 |
| last | repe_dom | pass 2 - pass 1 | [-0.046, +0.088] | 0.24 | [-56, +26] | 0.82 |
