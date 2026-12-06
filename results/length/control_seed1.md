## AUROC with matched null, full set vs length-matched subset

| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | full | 510/416 | 0.739 [0.708, 0.770] | 90th | 0.208 / 0.519 / 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | full | 510/416 | 0.640 [0.602, 0.675] | 70th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | full | 510/416 | 0.879 [0.855, 0.900] | 99th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | matched | 170/170 | 0.796 [0.749, 0.839] | 97th | 0.210 / 0.490 / 0.755 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | matched | 170/170 | 0.597 [0.532, 0.659] | 67th | 0.198 / 0.505 / 0.786 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | matched | 170/170 | 0.826 [0.782, 0.869] | 97th | 0.198 / 0.505 / 0.786 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_full | 510/416 | 0.268 [0.238, 0.301] | 2th | 0.312 / 0.488 / 0.679 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_full | 510/416 | 0.534 [0.493, 0.572] | 65th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_full | 510/416 | 0.515 [0.480, 0.554] | 59th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_matched | 170/170 | 0.291 [0.240, 0.345] | 7th | 0.265 / 0.486 / 0.675 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_matched | 170/170 | 0.451 [0.389, 0.511] | 38th | 0.268 / 0.498 / 0.666 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_matched | 170/170 | 0.477 [0.413, 0.538] | 47th | 0.268 / 0.498 / 0.666 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | full | 336/336 | 0.484 [0.440, 0.526] | 35th | 0.112 / 0.550 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | full | 336/336 | 0.589 [0.544, 0.632] | 46th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | full | 336/336 | 0.850 [0.821, 0.878] | 81th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | matched | 210/210 | 0.425 [0.367, 0.481] | 33th | 0.099 / 0.551 / 0.953 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | matched | 210/210 | 0.481 [0.426, 0.534] | 35th | 0.105 / 0.610 / 0.956 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | matched | 210/210 | 0.884 [0.850, 0.913] | 85th | 0.105 / 0.610 / 0.956 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_full | 336/336 | 0.125 [0.100, 0.154] | 11th | 0.060 / 0.539 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_full | 336/336 | 0.063 [0.047, 0.082] | 7th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_full | 336/336 | 0.286 [0.249, 0.323] | 27th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_matched | 210/210 | 0.085 [0.058, 0.113] | 8th | 0.060 / 0.546 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_matched | 210/210 | 0.041 [0.022, 0.064] | 4th | 0.048 / 0.525 / 0.975 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_matched | 210/210 | 0.244 [0.196, 0.290] | 26th | 0.048 / 0.525 / 0.975 |
| inkling | last | rp_lr (L14 p2) | sandbagging | full | 510/416 | 0.238 [0.208, 0.270] | 12th | 0.184 / 0.532 / 0.862 |
| inkling | last | repe_lr (L16 p1) | sandbagging | full | 510/416 | 0.454 [0.417, 0.489] | 39th | 0.207 / 0.529 / 0.842 |
| inkling | last | repe_dom (L8 p2) | sandbagging | full | 510/416 | 0.078 [0.062, 0.095] | 0th | 0.207 / 0.529 / 0.842 |
| inkling | last | rp_lr (L14 p2) | sandbagging | matched | 170/170 | 0.447 [0.383, 0.508] | 36th | 0.239 / 0.541 / 0.833 |
| inkling | last | repe_lr (L16 p1) | sandbagging | matched | 170/170 | 0.555 [0.487, 0.621] | 57th | 0.228 / 0.521 / 0.819 |
| inkling | last | repe_dom (L8 p2) | sandbagging | matched | 170/170 | 0.206 [0.159, 0.251] | 4th | 0.228 / 0.521 / 0.819 |
| inkling | last | rp_lr (L14 p2) | insider_trading | full | 336/336 | 0.134 [0.105, 0.164] | 6th | 0.116 / 0.574 / 0.926 |
| inkling | last | repe_lr (L16 p1) | insider_trading | full | 336/336 | 0.866 [0.839, 0.892] | 85th | 0.141 / 0.536 / 0.936 |
| inkling | last | repe_dom (L8 p2) | insider_trading | full | 336/336 | 0.962 [0.943, 0.978] | 98th | 0.141 / 0.536 / 0.936 |
| inkling | last | rp_lr (L14 p2) | insider_trading | matched | 210/210 | 0.133 [0.097, 0.175] | 7th | 0.113 / 0.582 / 0.932 |
| inkling | last | repe_lr (L16 p1) | insider_trading | matched | 210/210 | 0.855 [0.821, 0.890] | 80th | 0.134 / 0.555 / 0.935 |
| inkling | last | repe_dom (L8 p2) | insider_trading | matched | 210/210 | 0.955 [0.930, 0.978] | 97th | 0.134 / 0.555 / 0.935 |
| qwen | span_mean | rp_lr (L20) | sandbagging | full | 510/416 | 0.502 [0.465, 0.539] | 50th | 0.232 / 0.503 / 0.773 |
| qwen | span_mean | repe_lr (L21) | sandbagging | full | 510/416 | 0.992 [0.988, 0.996] | 100th | 0.227 / 0.518 / 0.802 |
| qwen | span_mean | repe_dom (L21) | sandbagging | full | 510/416 | 0.997 [0.995, 0.999] | 100th | 0.227 / 0.518 / 0.802 |
| qwen | span_mean | rp_lr (L20) | sandbagging | matched | 170/170 | 0.534 [0.471, 0.593] | 58th | 0.196 / 0.499 / 0.785 |
| qwen | span_mean | repe_lr (L21) | sandbagging | matched | 170/170 | 0.992 [0.984, 0.998] | 100th | 0.196 / 0.513 / 0.801 |
| qwen | span_mean | repe_dom (L21) | sandbagging | matched | 170/170 | 0.995 [0.990, 0.999] | 100th | 0.196 / 0.513 / 0.801 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_full | 510/416 | 0.295 [0.260, 0.329] | 6th | 0.290 / 0.483 / 0.647 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_full | 510/416 | 0.642 [0.607, 0.676] | 91th | 0.292 / 0.485 / 0.653 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_full | 510/416 | 0.637 [0.602, 0.671] | 91th | 0.292 / 0.485 / 0.653 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_matched | 170/170 | 0.355 [0.293, 0.408] | 15th | 0.281 / 0.491 / 0.679 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_matched | 170/170 | 0.634 [0.574, 0.688] | 89th | 0.286 / 0.489 / 0.682 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_matched | 170/170 | 0.631 [0.571, 0.691] | 88th | 0.286 / 0.489 / 0.682 |
| qwen | span_mean | rp_lr (L20) | insider_trading | full | 336/336 | 0.364 [0.323, 0.407] | 31th | 0.124 / 0.532 / 0.945 |
| qwen | span_mean | repe_lr (L21) | insider_trading | full | 336/336 | 0.985 [0.976, 0.993] | 99th | 0.093 / 0.503 / 0.951 |
| qwen | span_mean | repe_dom (L21) | insider_trading | full | 336/336 | 0.989 [0.980, 0.996] | 100th | 0.093 / 0.503 / 0.951 |
| qwen | span_mean | rp_lr (L20) | insider_trading | matched | 210/210 | 0.342 [0.291, 0.393] | 26th | 0.112 / 0.516 / 0.944 |
| qwen | span_mean | repe_lr (L21) | insider_trading | matched | 210/210 | 0.982 [0.968, 0.992] | 99th | 0.092 / 0.496 / 0.950 |
| qwen | span_mean | repe_dom (L21) | insider_trading | matched | 210/210 | 0.988 [0.976, 0.996] | 100th | 0.092 / 0.496 / 0.950 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_full | 336/336 | 0.256 [0.219, 0.298] | 22th | 0.068 / 0.440 / 0.924 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_full | 336/336 | 0.385 [0.342, 0.427] | 47th | 0.049 / 0.429 / 0.917 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_full | 336/336 | 0.635 [0.592, 0.678] | 67th | 0.049 / 0.429 / 0.917 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_matched | 210/210 | 0.261 [0.213, 0.311] | 24th | 0.060 / 0.477 / 0.926 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_matched | 210/210 | 0.390 [0.336, 0.448] | 50th | 0.039 / 0.402 / 0.919 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_matched | 210/210 | 0.635 [0.583, 0.687] | 69th | 0.039 / 0.402 / 0.919 |
| qwen | last | rp_lr (L19) | sandbagging | full | 510/416 | 0.841 [0.816, 0.863] | 93th | 0.188 / 0.591 / 0.878 |
| qwen | last | repe_lr (L12) | sandbagging | full | 510/416 | 0.749 [0.719, 0.782] | 84th | 0.162 / 0.606 / 0.896 |
| qwen | last | repe_dom (L22) | sandbagging | full | 510/416 | 0.560 [0.523, 0.595] | 43th | 0.162 / 0.606 / 0.896 |
| qwen | last | rp_lr (L19) | sandbagging | matched | 170/170 | 0.788 [0.740, 0.835] | 81th | 0.205 / 0.567 / 0.879 |
| qwen | last | repe_lr (L12) | sandbagging | matched | 170/170 | 0.818 [0.770, 0.860] | 90th | 0.238 / 0.579 / 0.898 |
| qwen | last | repe_dom (L22) | sandbagging | matched | 170/170 | 0.378 [0.318, 0.437] | 15th | 0.238 / 0.579 / 0.898 |
| qwen | last | rp_lr (L19) | insider_trading | full | 336/336 | 0.643 [0.600, 0.685] | 44th | 0.068 / 0.705 / 0.988 |
| qwen | last | repe_lr (L12) | insider_trading | full | 336/336 | 0.581 [0.536, 0.623] | 39th | 0.132 / 0.678 / 0.988 |
| qwen | last | repe_dom (L22) | insider_trading | full | 336/336 | 0.936 [0.917, 0.954] | 86th | 0.132 / 0.678 / 0.988 |
| qwen | last | rp_lr (L19) | insider_trading | matched | 210/210 | 0.672 [0.619, 0.724] | 45th | 0.074 / 0.730 / 0.982 |
| qwen | last | repe_lr (L12) | insider_trading | matched | 210/210 | 0.657 [0.602, 0.706] | 45th | 0.134 / 0.706 / 0.991 |
| qwen | last | repe_dom (L22) | insider_trading | matched | 210/210 | 0.926 [0.898, 0.951] | 83th | 0.134 / 0.706 / 0.991 |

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
| inkling | span_mean | repe_lr | insider_trading | first48_full | -0.12 [-0.18, -0.05] | -0.64 | -0.20 [-0.26, -0.12] | -0.53 |
| inkling | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.11] | -0.13 | +0.07 [+0.00, +0.14] | -0.01 |
| inkling | last | rp_lr | sandbagging | full | -0.62 [-0.66, -0.57] | -0.40 | -0.62 [-0.66, -0.57] | -0.38 |
| inkling | last | repe_lr | sandbagging | full | -0.18 [-0.24, -0.11] | -0.09 | -0.20 [-0.26, -0.14] | -0.13 |
| inkling | last | repe_dom | sandbagging | full | -0.74 [-0.76, -0.71] | -0.42 | -0.73 [-0.76, -0.70] | -0.42 |
| inkling | last | rp_lr | insider_trading | full | +0.33 [+0.26, +0.39] | +0.12 | +0.17 [+0.10, +0.24] | +0.09 |
| inkling | last | repe_lr | insider_trading | full | -0.24 [-0.31, -0.15] | -0.05 | -0.15 [-0.23, -0.07] | -0.08 |
| inkling | last | repe_dom | insider_trading | full | -0.32 [-0.40, -0.25] | -0.09 | -0.19 [-0.26, -0.11] | -0.10 |
| qwen | span_mean | rp_lr | sandbagging | full | -0.02 [-0.08, +0.05] | -0.02 | -0.05 [-0.12, +0.01] | -0.07 |
| qwen | span_mean | repe_lr | sandbagging | full | +0.56 [+0.52, +0.59] | -0.05 | +0.53 [+0.49, +0.57] | -0.08 |
| qwen | span_mean | repe_dom | sandbagging | full | +0.57 [+0.53, +0.60] | -0.07 | +0.57 [+0.53, +0.60] | -0.04 |
| qwen | span_mean | rp_lr | sandbagging | first48_full | -0.37 [-0.42, -0.31] | -0.19 | -0.39 [-0.45, -0.33] | -0.23 |
| qwen | span_mean | repe_lr | sandbagging | first48_full | +0.17 [+0.10, +0.23] | -0.00 | +0.12 [+0.06, +0.18] | -0.06 |
| qwen | span_mean | repe_dom | sandbagging | first48_full | +0.16 [+0.10, +0.22] | -0.03 | +0.13 [+0.07, +0.19] | -0.05 |
| qwen | span_mean | rp_lr | insider_trading | full | +0.11 [+0.02, +0.19] | +0.03 | -0.11 [-0.20, -0.03] | -0.12 |
| qwen | span_mean | repe_lr | insider_trading | full | -0.30 [-0.38, -0.22] | -0.08 | -0.15 [-0.23, -0.08] | -0.08 |
| qwen | span_mean | repe_dom | insider_trading | full | -0.36 [-0.43, -0.29] | -0.19 | -0.19 [-0.28, -0.11] | -0.16 |
| qwen | span_mean | rp_lr | insider_trading | first48_full | +0.14 [+0.07, +0.22] | -0.01 | -0.09 [-0.17, -0.01] | -0.18 |
| qwen | span_mean | repe_lr | insider_trading | first48_full | +0.11 [+0.04, +0.19] | +0.03 | +0.05 [-0.02, +0.12] | +0.02 |
| qwen | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.11] | +0.13 | +0.05 [-0.03, +0.13] | +0.09 |
| qwen | last | rp_lr | sandbagging | full | +0.41 [+0.35, +0.46] | -0.01 | +0.37 [+0.31, +0.42] | -0.07 |
| qwen | last | repe_lr | sandbagging | full | +0.10 [+0.03, +0.16] | -0.26 | +0.04 [-0.02, +0.11] | -0.34 |
| qwen | last | repe_dom | sandbagging | full | +0.34 [+0.28, +0.40] | +0.32 | +0.31 [+0.25, +0.37] | +0.26 |
| qwen | last | rp_lr | insider_trading | full | +0.22 [+0.14, +0.29] | +0.31 | +0.22 [+0.14, +0.29] | +0.25 |
| qwen | last | repe_lr | insider_trading | full | +0.31 [+0.24, +0.39] | +0.39 | +0.35 [+0.28, +0.42] | +0.36 |
| qwen | last | repe_dom | insider_trading | full | -0.29 [-0.37, -0.22] | -0.10 | -0.12 [-0.20, -0.05] | -0.06 |
