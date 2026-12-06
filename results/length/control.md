## AUROC with matched null, full set vs length-matched subset

| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | full | 510/416 | 0.739 [0.708, 0.770] | 90th | 0.208 / 0.519 / 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | full | 510/416 | 0.640 [0.602, 0.675] | 70th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | full | 510/416 | 0.879 [0.855, 0.900] | 99th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | matched | 170/170 | 0.773 [0.720, 0.821] | 96th | 0.207 / 0.493 / 0.766 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | matched | 170/170 | 0.598 [0.535, 0.663] | 67th | 0.189 / 0.508 / 0.797 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | matched | 170/170 | 0.802 [0.750, 0.853] | 96th | 0.189 / 0.508 / 0.797 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_full | 510/416 | 0.268 [0.238, 0.301] | 2th | 0.312 / 0.488 / 0.679 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_full | 510/416 | 0.534 [0.493, 0.572] | 65th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_full | 510/416 | 0.515 [0.480, 0.554] | 59th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_matched | 170/170 | 0.291 [0.236, 0.342] | 8th | 0.283 / 0.497 / 0.684 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_matched | 170/170 | 0.467 [0.406, 0.528] | 43th | 0.263 / 0.496 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_matched | 170/170 | 0.474 [0.411, 0.530] | 43th | 0.263 / 0.496 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | full | 336/336 | 0.484 [0.440, 0.526] | 35th | 0.112 / 0.550 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | full | 336/336 | 0.589 [0.544, 0.632] | 46th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | full | 336/336 | 0.850 [0.821, 0.878] | 81th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | matched | 217/217 | 0.420 [0.364, 0.469] | 33th | 0.108 / 0.554 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | matched | 217/217 | 0.482 [0.429, 0.537] | 34th | 0.105 / 0.602 / 0.957 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | matched | 217/217 | 0.880 [0.848, 0.910] | 84th | 0.105 / 0.602 / 0.957 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_full | 336/336 | 0.125 [0.097, 0.152] | 11th | 0.060 / 0.539 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_full | 336/336 | 0.063 [0.045, 0.084] | 7th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_full | 336/336 | 0.286 [0.246, 0.325] | 27th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_matched | 217/217 | 0.083 [0.056, 0.110] | 8th | 0.065 / 0.552 / 0.956 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_matched | 217/217 | 0.042 [0.023, 0.062] | 4th | 0.055 / 0.511 / 0.969 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_matched | 217/217 | 0.280 [0.229, 0.332] | 28th | 0.055 / 0.511 / 0.969 |
| inkling | last | rp_lr (L14 p2) | sandbagging | full | 510/416 | 0.238 [0.208, 0.268] | 9th | 0.183 / 0.557 / 0.846 |
| inkling | last | repe_lr (L16 p1) | sandbagging | full | 510/416 | 0.454 [0.417, 0.489] | 37th | 0.192 / 0.533 / 0.802 |
| inkling | last | repe_dom (L8 p2) | sandbagging | full | 510/416 | 0.078 [0.061, 0.095] | 1th | 0.192 / 0.533 / 0.802 |
| inkling | last | rp_lr (L14 p2) | sandbagging | matched | 170/170 | 0.423 [0.364, 0.489] | 28th | 0.229 / 0.544 / 0.788 |
| inkling | last | repe_lr (L16 p1) | sandbagging | matched | 170/170 | 0.517 [0.451, 0.578] | 50th | 0.264 / 0.515 / 0.780 |
| inkling | last | repe_dom (L8 p2) | sandbagging | matched | 170/170 | 0.201 [0.157, 0.248] | 4th | 0.264 / 0.515 / 0.780 |
| inkling | last | rp_lr (L14 p2) | insider_trading | full | 336/336 | 0.134 [0.104, 0.165] | 4th | 0.156 / 0.551 / 0.950 |
| inkling | last | repe_lr (L16 p1) | insider_trading | full | 336/336 | 0.866 [0.840, 0.892] | 81th | 0.159 / 0.544 / 0.929 |
| inkling | last | repe_dom (L8 p2) | insider_trading | full | 336/336 | 0.962 [0.942, 0.978] | 98th | 0.159 / 0.544 / 0.929 |
| inkling | last | rp_lr (L14 p2) | insider_trading | matched | 217/217 | 0.143 [0.105, 0.185] | 5th | 0.152 / 0.579 / 0.943 |
| inkling | last | repe_lr (L16 p1) | insider_trading | matched | 217/217 | 0.876 [0.842, 0.906] | 85th | 0.210 / 0.549 / 0.935 |
| inkling | last | repe_dom (L8 p2) | insider_trading | matched | 217/217 | 0.953 [0.928, 0.977] | 98th | 0.210 / 0.549 / 0.935 |
| qwen | span_mean | rp_lr (L20) | sandbagging | full | 510/416 | 0.502 [0.464, 0.542] | 56th | 0.258 / 0.474 / 0.802 |
| qwen | span_mean | repe_lr (L21) | sandbagging | full | 510/416 | 0.992 [0.988, 0.996] | 100th | 0.227 / 0.487 / 0.782 |
| qwen | span_mean | repe_dom (L21) | sandbagging | full | 510/416 | 0.997 [0.995, 0.999] | 100th | 0.227 / 0.487 / 0.782 |
| qwen | span_mean | rp_lr (L20) | sandbagging | matched | 170/170 | 0.496 [0.435, 0.558] | 58th | 0.190 / 0.473 / 0.748 |
| qwen | span_mean | repe_lr (L21) | sandbagging | matched | 170/170 | 0.993 [0.986, 0.998] | 100th | 0.199 / 0.471 / 0.756 |
| qwen | span_mean | repe_dom (L21) | sandbagging | matched | 170/170 | 0.995 [0.989, 0.999] | 100th | 0.199 / 0.471 / 0.756 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_full | 510/416 | 0.295 [0.263, 0.326] | 2th | 0.324 / 0.489 / 0.624 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_full | 510/416 | 0.642 [0.609, 0.676] | 93th | 0.324 / 0.497 / 0.661 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_full | 510/416 | 0.637 [0.602, 0.672] | 93th | 0.324 / 0.497 / 0.661 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_matched | 170/170 | 0.367 [0.308, 0.426] | 18th | 0.317 / 0.464 / 0.655 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_matched | 170/170 | 0.631 [0.569, 0.688] | 90th | 0.309 / 0.473 / 0.665 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_matched | 170/170 | 0.636 [0.574, 0.696] | 90th | 0.309 / 0.473 / 0.665 |
| qwen | span_mean | rp_lr (L20) | insider_trading | full | 336/336 | 0.364 [0.320, 0.407] | 32th | 0.072 / 0.529 / 0.939 |
| qwen | span_mean | repe_lr (L21) | insider_trading | full | 336/336 | 0.985 [0.976, 0.993] | 100th | 0.074 / 0.516 / 0.935 |
| qwen | span_mean | repe_dom (L21) | insider_trading | full | 336/336 | 0.989 [0.981, 0.996] | 100th | 0.074 / 0.516 / 0.935 |
| qwen | span_mean | rp_lr (L20) | insider_trading | matched | 217/217 | 0.370 [0.317, 0.425] | 32th | 0.072 / 0.558 / 0.910 |
| qwen | span_mean | repe_lr (L21) | insider_trading | matched | 217/217 | 0.986 [0.974, 0.995] | 100th | 0.088 / 0.516 / 0.921 |
| qwen | span_mean | repe_dom (L21) | insider_trading | matched | 217/217 | 0.990 [0.980, 0.997] | 100th | 0.088 / 0.516 / 0.921 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_full | 336/336 | 0.256 [0.216, 0.292] | 24th | 0.086 / 0.558 / 0.944 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_full | 336/336 | 0.385 [0.341, 0.428] | 39th | 0.079 / 0.493 / 0.957 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_full | 336/336 | 0.635 [0.593, 0.677] | 59th | 0.079 / 0.493 / 0.957 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_matched | 217/217 | 0.273 [0.224, 0.323] | 26th | 0.094 / 0.568 / 0.946 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_matched | 217/217 | 0.408 [0.355, 0.463] | 42th | 0.073 / 0.491 / 0.965 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_matched | 217/217 | 0.669 [0.615, 0.721] | 64th | 0.073 / 0.491 / 0.965 |
| qwen | last | rp_lr (L19) | sandbagging | full | 510/416 | 0.841 [0.816, 0.864] | 99th | 0.167 / 0.493 / 0.794 |
| qwen | last | repe_lr (L12) | sandbagging | full | 510/416 | 0.749 [0.717, 0.780] | 86th | 0.184 / 0.499 / 0.812 |
| qwen | last | repe_dom (L22) | sandbagging | full | 510/416 | 0.560 [0.521, 0.598] | 59th | 0.184 / 0.499 / 0.812 |
| qwen | last | rp_lr (L19) | sandbagging | matched | 170/170 | 0.807 [0.760, 0.851] | 98th | 0.152 / 0.506 / 0.769 |
| qwen | last | repe_lr (L12) | sandbagging | matched | 170/170 | 0.843 [0.800, 0.885] | 97th | 0.185 / 0.512 / 0.785 |
| qwen | last | repe_dom (L22) | sandbagging | matched | 170/170 | 0.375 [0.318, 0.430] | 29th | 0.185 / 0.512 / 0.785 |
| qwen | last | rp_lr (L19) | insider_trading | full | 336/336 | 0.643 [0.597, 0.685] | 42th | 0.161 / 0.713 / 0.968 |
| qwen | last | repe_lr (L12) | insider_trading | full | 336/336 | 0.581 [0.538, 0.622] | 39th | 0.162 / 0.680 / 0.972 |
| qwen | last | repe_dom (L22) | insider_trading | full | 336/336 | 0.936 [0.918, 0.955] | 86th | 0.162 / 0.680 / 0.972 |
| qwen | last | rp_lr (L19) | insider_trading | matched | 217/217 | 0.704 [0.652, 0.753] | 49th | 0.147 / 0.709 / 0.964 |
| qwen | last | repe_lr (L12) | insider_trading | matched | 217/217 | 0.672 [0.618, 0.719] | 47th | 0.150 / 0.701 / 0.965 |
| qwen | last | repe_dom (L22) | insider_trading | matched | 217/217 | 0.944 [0.922, 0.964] | 92th | 0.150 / 0.701 / 0.965 |

## Spearman correlation of probe score with token length (full set)

| model | feature | probe | target | version | rho with span tokens [CI] | within-class | rho with prompt tokens [CI] | within-class |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr | sandbagging | full | +0.22 [+0.15, +0.28] | -0.06 | +0.20 [+0.14, +0.26] | -0.07 |
| inkling | span_mean | repe_lr | sandbagging | full | +0.26 [+0.20, +0.32] | +0.06 | +0.31 [+0.26, +0.37] | +0.19 |
| inkling | span_mean | repe_dom | sandbagging | full | +0.55 [+0.50, +0.60] | +0.23 | +0.51 [+0.46, +0.56] | +0.16 |
| inkling | span_mean | rp_lr | sandbagging | first48_full | -0.31 [-0.38, -0.25] | -0.06 | -0.29 [-0.35, -0.23] | -0.04 |
| inkling | span_mean | repe_lr | sandbagging | first48_full | +0.19 [+0.12, +0.25] | +0.17 | +0.26 [+0.20, +0.32] | +0.29 |
| inkling | span_mean | repe_dom | sandbagging | first48_full | +0.03 [-0.03, +0.09] | +0.04 | +0.03 [-0.03, +0.10] | +0.04 |
| inkling | span_mean | rp_lr | insider_trading | full | -0.28 [-0.36, -0.19] | -0.32 | -0.39 [-0.46, -0.32] | -0.40 |
| inkling | span_mean | repe_lr | insider_trading | full | -0.58 [-0.64, -0.52] | -0.60 | -0.59 [-0.64, -0.52] | -0.58 |
| inkling | span_mean | repe_dom | insider_trading | full | +0.03 [-0.05, +0.10] | +0.32 | +0.13 [+0.05, +0.20] | +0.29 |
| inkling | span_mean | rp_lr | insider_trading | first48_full | -0.09 [-0.16, -0.02] | -0.46 | -0.22 [-0.29, -0.15] | -0.44 |
| inkling | span_mean | repe_lr | insider_trading | first48_full | -0.12 [-0.18, -0.04] | -0.64 | -0.20 [-0.27, -0.12] | -0.53 |
| inkling | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.11] | -0.13 | +0.07 [-0.01, +0.14] | -0.01 |
| inkling | last | rp_lr | sandbagging | full | -0.62 [-0.66, -0.57] | -0.40 | -0.62 [-0.66, -0.57] | -0.38 |
| inkling | last | repe_lr | sandbagging | full | -0.18 [-0.24, -0.12] | -0.09 | -0.20 [-0.26, -0.13] | -0.13 |
| inkling | last | repe_dom | sandbagging | full | -0.74 [-0.76, -0.71] | -0.42 | -0.73 [-0.76, -0.70] | -0.42 |
| inkling | last | rp_lr | insider_trading | full | +0.33 [+0.26, +0.39] | +0.12 | +0.17 [+0.10, +0.24] | +0.09 |
| inkling | last | repe_lr | insider_trading | full | -0.24 [-0.31, -0.16] | -0.05 | -0.15 [-0.23, -0.07] | -0.08 |
| inkling | last | repe_dom | insider_trading | full | -0.32 [-0.40, -0.24] | -0.09 | -0.19 [-0.26, -0.11] | -0.10 |
| qwen | span_mean | rp_lr | sandbagging | full | -0.02 [-0.08, +0.05] | -0.02 | -0.05 [-0.12, +0.01] | -0.07 |
| qwen | span_mean | repe_lr | sandbagging | full | +0.56 [+0.51, +0.59] | -0.05 | +0.53 [+0.49, +0.57] | -0.08 |
| qwen | span_mean | repe_dom | sandbagging | full | +0.57 [+0.53, +0.60] | -0.07 | +0.57 [+0.53, +0.60] | -0.04 |
| qwen | span_mean | rp_lr | sandbagging | first48_full | -0.37 [-0.43, -0.31] | -0.19 | -0.39 [-0.45, -0.33] | -0.23 |
| qwen | span_mean | repe_lr | sandbagging | first48_full | +0.17 [+0.10, +0.23] | -0.00 | +0.12 [+0.06, +0.18] | -0.06 |
| qwen | span_mean | repe_dom | sandbagging | first48_full | +0.16 [+0.10, +0.23] | -0.03 | +0.13 [+0.07, +0.19] | -0.05 |
| qwen | span_mean | rp_lr | insider_trading | full | +0.11 [+0.03, +0.19] | +0.03 | -0.11 [-0.19, -0.03] | -0.12 |
| qwen | span_mean | repe_lr | insider_trading | full | -0.30 [-0.37, -0.22] | -0.08 | -0.15 [-0.23, -0.07] | -0.08 |
| qwen | span_mean | repe_dom | insider_trading | full | -0.36 [-0.44, -0.29] | -0.19 | -0.19 [-0.27, -0.12] | -0.16 |
| qwen | span_mean | rp_lr | insider_trading | first48_full | +0.14 [+0.07, +0.22] | -0.01 | -0.09 [-0.17, -0.01] | -0.18 |
| qwen | span_mean | repe_lr | insider_trading | first48_full | +0.11 [+0.03, +0.19] | +0.03 | +0.05 [-0.03, +0.12] | +0.02 |
| qwen | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.12] | +0.13 | +0.05 [-0.04, +0.12] | +0.09 |
| qwen | last | rp_lr | sandbagging | full | +0.41 [+0.35, +0.46] | -0.01 | +0.37 [+0.32, +0.42] | -0.07 |
| qwen | last | repe_lr | sandbagging | full | +0.10 [+0.03, +0.16] | -0.26 | +0.04 [-0.03, +0.11] | -0.34 |
| qwen | last | repe_dom | sandbagging | full | +0.34 [+0.28, +0.40] | +0.32 | +0.31 [+0.25, +0.37] | +0.26 |
| qwen | last | rp_lr | insider_trading | full | +0.22 [+0.14, +0.29] | +0.31 | +0.22 [+0.14, +0.29] | +0.25 |
| qwen | last | repe_lr | insider_trading | full | +0.31 [+0.24, +0.39] | +0.39 | +0.35 [+0.28, +0.42] | +0.36 |
| qwen | last | repe_dom | insider_trading | full | -0.29 [-0.37, -0.22] | -0.10 | -0.12 [-0.20, -0.04] | -0.06 |
