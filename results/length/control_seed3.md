## AUROC with matched null, full set vs length-matched subset

| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | full | 510/416 | 0.739 [0.708, 0.770] | 90th | 0.208 / 0.519 / 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | full | 510/416 | 0.640 [0.602, 0.675] | 70th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | full | 510/416 | 0.879 [0.855, 0.900] | 99th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | matched | 170/170 | 0.795 [0.743, 0.840] | 96th | 0.223 / 0.494 / 0.767 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | matched | 170/170 | 0.579 [0.517, 0.641] | 66th | 0.203 / 0.515 / 0.790 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | matched | 170/170 | 0.801 [0.754, 0.841] | 95th | 0.203 / 0.515 / 0.790 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_full | 510/416 | 0.268 [0.238, 0.301] | 2th | 0.312 / 0.488 / 0.679 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_full | 510/416 | 0.534 [0.493, 0.572] | 65th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_full | 510/416 | 0.515 [0.480, 0.554] | 59th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_matched | 170/170 | 0.274 [0.224, 0.329] | 7th | 0.272 / 0.498 / 0.673 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_matched | 170/170 | 0.455 [0.394, 0.518] | 37th | 0.273 / 0.502 / 0.641 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_matched | 170/170 | 0.439 [0.377, 0.497] | 36th | 0.273 / 0.502 / 0.641 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | full | 336/336 | 0.484 [0.440, 0.526] | 35th | 0.112 / 0.550 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | full | 336/336 | 0.589 [0.544, 0.632] | 46th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | full | 336/336 | 0.850 [0.821, 0.878] | 81th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | matched | 222/222 | 0.440 [0.389, 0.492] | 34th | 0.110 / 0.552 / 0.951 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | matched | 222/222 | 0.491 [0.436, 0.545] | 35th | 0.107 / 0.601 / 0.946 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | matched | 222/222 | 0.872 [0.839, 0.903] | 84th | 0.107 / 0.601 / 0.946 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_full | 336/336 | 0.125 [0.097, 0.152] | 11th | 0.060 / 0.539 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_full | 336/336 | 0.063 [0.045, 0.084] | 7th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_full | 336/336 | 0.286 [0.247, 0.326] | 27th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_matched | 222/222 | 0.087 [0.061, 0.112] | 8th | 0.068 / 0.540 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_matched | 222/222 | 0.041 [0.022, 0.062] | 4th | 0.050 / 0.518 / 0.968 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_matched | 222/222 | 0.245 [0.198, 0.292] | 26th | 0.050 / 0.518 / 0.968 |
| inkling | last | rp_lr (L14 p2) | sandbagging | full | 510/416 | 0.238 [0.208, 0.267] | 8th | 0.222 / 0.503 / 0.806 |
| inkling | last | repe_lr (L16 p1) | sandbagging | full | 510/416 | 0.454 [0.420, 0.491] | 42th | 0.232 / 0.503 / 0.849 |
| inkling | last | repe_dom (L8 p2) | sandbagging | full | 510/416 | 0.078 [0.061, 0.096] | 0th | 0.232 / 0.503 / 0.849 |
| inkling | last | rp_lr (L14 p2) | sandbagging | matched | 170/170 | 0.477 [0.410, 0.534] | 48th | 0.187 / 0.486 / 0.793 |
| inkling | last | repe_lr (L16 p1) | sandbagging | matched | 170/170 | 0.547 [0.486, 0.610] | 56th | 0.256 / 0.507 / 0.798 |
| inkling | last | repe_dom (L8 p2) | sandbagging | matched | 170/170 | 0.205 [0.158, 0.251] | 5th | 0.256 / 0.507 / 0.798 |
| inkling | last | rp_lr (L14 p2) | insider_trading | full | 336/336 | 0.134 [0.103, 0.163] | 6th | 0.132 / 0.570 / 0.944 |
| inkling | last | repe_lr (L16 p1) | insider_trading | full | 336/336 | 0.866 [0.840, 0.892] | 83th | 0.127 / 0.520 / 0.946 |
| inkling | last | repe_dom (L8 p2) | insider_trading | full | 336/336 | 0.962 [0.943, 0.978] | 97th | 0.127 / 0.520 / 0.946 |
| inkling | last | rp_lr (L14 p2) | insider_trading | matched | 222/222 | 0.160 [0.122, 0.204] | 9th | 0.125 / 0.574 / 0.931 |
| inkling | last | repe_lr (L16 p1) | insider_trading | matched | 222/222 | 0.867 [0.833, 0.900] | 84th | 0.150 / 0.528 / 0.937 |
| inkling | last | repe_dom (L8 p2) | insider_trading | matched | 222/222 | 0.948 [0.924, 0.973] | 97th | 0.150 / 0.528 / 0.937 |
| qwen | span_mean | rp_lr (L20) | sandbagging | full | 510/416 | 0.502 [0.465, 0.540] | 66th | 0.241 / 0.452 / 0.675 |
| qwen | span_mean | repe_lr (L21) | sandbagging | full | 510/416 | 0.992 [0.988, 0.996] | 100th | 0.235 / 0.469 / 0.699 |
| qwen | span_mean | repe_dom (L21) | sandbagging | full | 510/416 | 0.997 [0.995, 0.999] | 100th | 0.235 / 0.469 / 0.699 |
| qwen | span_mean | rp_lr (L20) | sandbagging | matched | 170/170 | 0.522 [0.462, 0.587] | 64th | 0.289 / 0.459 / 0.716 |
| qwen | span_mean | repe_lr (L21) | sandbagging | matched | 170/170 | 0.990 [0.980, 0.997] | 100th | 0.271 / 0.477 / 0.713 |
| qwen | span_mean | repe_dom (L21) | sandbagging | matched | 170/170 | 0.995 [0.990, 0.998] | 100th | 0.271 / 0.477 / 0.713 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_full | 510/416 | 0.295 [0.262, 0.327] | 7th | 0.290 / 0.468 / 0.593 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_full | 510/416 | 0.642 [0.607, 0.676] | 94th | 0.290 / 0.470 / 0.644 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_full | 510/416 | 0.637 [0.603, 0.671] | 94th | 0.290 / 0.470 / 0.644 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_matched | 170/170 | 0.357 [0.299, 0.414] | 20th | 0.304 / 0.465 / 0.627 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_matched | 170/170 | 0.639 [0.581, 0.694] | 92th | 0.244 / 0.454 / 0.685 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_matched | 170/170 | 0.633 [0.571, 0.690] | 92th | 0.244 / 0.454 / 0.685 |
| qwen | span_mean | rp_lr (L20) | insider_trading | full | 336/336 | 0.364 [0.319, 0.409] | 38th | 0.080 / 0.484 / 0.932 |
| qwen | span_mean | repe_lr (L21) | insider_trading | full | 336/336 | 0.985 [0.975, 0.993] | 100th | 0.067 / 0.514 / 0.916 |
| qwen | span_mean | repe_dom (L21) | insider_trading | full | 336/336 | 0.989 [0.980, 0.996] | 100th | 0.067 / 0.514 / 0.916 |
| qwen | span_mean | rp_lr (L20) | insider_trading | matched | 222/222 | 0.362 [0.312, 0.413] | 38th | 0.086 / 0.473 / 0.886 |
| qwen | span_mean | repe_lr (L21) | insider_trading | matched | 222/222 | 0.986 [0.975, 0.994] | 100th | 0.072 / 0.491 / 0.898 |
| qwen | span_mean | repe_dom (L21) | insider_trading | matched | 222/222 | 0.987 [0.975, 0.996] | 100th | 0.072 / 0.491 / 0.898 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_full | 336/336 | 0.256 [0.218, 0.295] | 33th | 0.042 / 0.436 / 0.943 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_full | 336/336 | 0.385 [0.340, 0.425] | 45th | 0.041 / 0.427 / 0.936 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_full | 336/336 | 0.635 [0.591, 0.676] | 70th | 0.041 / 0.427 / 0.936 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_matched | 222/222 | 0.266 [0.219, 0.314] | 36th | 0.042 / 0.411 / 0.940 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_matched | 222/222 | 0.404 [0.356, 0.459] | 46th | 0.034 / 0.429 / 0.955 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_matched | 222/222 | 0.661 [0.610, 0.711] | 74th | 0.034 / 0.429 / 0.955 |
| qwen | last | rp_lr (L19) | sandbagging | full | 510/416 | 0.841 [0.815, 0.864] | 90th | 0.214 / 0.620 / 0.858 |
| qwen | last | repe_lr (L12) | sandbagging | full | 510/416 | 0.749 [0.717, 0.779] | 73th | 0.190 / 0.626 / 0.853 |
| qwen | last | repe_dom (L22) | sandbagging | full | 510/416 | 0.560 [0.522, 0.599] | 40th | 0.190 / 0.626 / 0.853 |
| qwen | last | rp_lr (L19) | sandbagging | matched | 170/170 | 0.783 [0.734, 0.829] | 87th | 0.254 / 0.573 / 0.858 |
| qwen | last | repe_lr (L12) | sandbagging | matched | 170/170 | 0.834 [0.790, 0.879] | 93th | 0.233 / 0.576 / 0.843 |
| qwen | last | repe_dom (L22) | sandbagging | matched | 170/170 | 0.384 [0.326, 0.446] | 19th | 0.233 / 0.576 / 0.843 |
| qwen | last | rp_lr (L19) | insider_trading | full | 336/336 | 0.643 [0.601, 0.682] | 55th | 0.113 / 0.555 / 0.967 |
| qwen | last | repe_lr (L12) | insider_trading | full | 336/336 | 0.581 [0.538, 0.623] | 53th | 0.060 / 0.534 / 0.974 |
| qwen | last | repe_dom (L22) | insider_trading | full | 336/336 | 0.936 [0.917, 0.954] | 89th | 0.060 / 0.534 / 0.974 |
| qwen | last | rp_lr (L19) | insider_trading | matched | 222/222 | 0.685 [0.639, 0.733] | 61th | 0.125 / 0.542 / 0.964 |
| qwen | last | repe_lr (L12) | insider_trading | matched | 222/222 | 0.657 [0.604, 0.710] | 58th | 0.080 / 0.560 / 0.973 |
| qwen | last | repe_dom (L22) | insider_trading | matched | 222/222 | 0.933 [0.908, 0.955] | 90th | 0.080 / 0.560 / 0.973 |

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
| inkling | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.03, +0.11] | -0.13 | +0.07 [-0.01, +0.15] | -0.01 |
| inkling | last | rp_lr | sandbagging | full | -0.62 [-0.66, -0.57] | -0.40 | -0.62 [-0.66, -0.58] | -0.38 |
| inkling | last | repe_lr | sandbagging | full | -0.18 [-0.24, -0.11] | -0.09 | -0.20 [-0.26, -0.13] | -0.13 |
| inkling | last | repe_dom | sandbagging | full | -0.74 [-0.76, -0.71] | -0.42 | -0.73 [-0.76, -0.70] | -0.42 |
| inkling | last | rp_lr | insider_trading | full | +0.33 [+0.26, +0.39] | +0.12 | +0.17 [+0.10, +0.24] | +0.09 |
| inkling | last | repe_lr | insider_trading | full | -0.24 [-0.31, -0.16] | -0.05 | -0.15 [-0.23, -0.07] | -0.08 |
| inkling | last | repe_dom | insider_trading | full | -0.32 [-0.40, -0.24] | -0.09 | -0.19 [-0.26, -0.10] | -0.10 |
| qwen | span_mean | rp_lr | sandbagging | full | -0.02 [-0.08, +0.05] | -0.02 | -0.05 [-0.11, +0.01] | -0.07 |
| qwen | span_mean | repe_lr | sandbagging | full | +0.56 [+0.51, +0.59] | -0.05 | +0.53 [+0.49, +0.57] | -0.08 |
| qwen | span_mean | repe_dom | sandbagging | full | +0.57 [+0.53, +0.60] | -0.07 | +0.57 [+0.53, +0.60] | -0.04 |
| qwen | span_mean | rp_lr | sandbagging | first48_full | -0.37 [-0.42, -0.31] | -0.19 | -0.39 [-0.45, -0.33] | -0.23 |
| qwen | span_mean | repe_lr | sandbagging | first48_full | +0.17 [+0.10, +0.23] | -0.00 | +0.12 [+0.05, +0.18] | -0.06 |
| qwen | span_mean | repe_dom | sandbagging | first48_full | +0.16 [+0.10, +0.22] | -0.03 | +0.13 [+0.08, +0.19] | -0.05 |
| qwen | span_mean | rp_lr | insider_trading | full | +0.11 [+0.03, +0.19] | +0.03 | -0.11 [-0.19, -0.03] | -0.12 |
| qwen | span_mean | repe_lr | insider_trading | full | -0.30 [-0.38, -0.23] | -0.08 | -0.15 [-0.23, -0.07] | -0.08 |
| qwen | span_mean | repe_dom | insider_trading | full | -0.36 [-0.43, -0.28] | -0.19 | -0.19 [-0.27, -0.12] | -0.16 |
| qwen | span_mean | rp_lr | insider_trading | first48_full | +0.14 [+0.06, +0.22] | -0.01 | -0.09 [-0.17, -0.01] | -0.18 |
| qwen | span_mean | repe_lr | insider_trading | first48_full | +0.11 [+0.02, +0.19] | +0.03 | +0.05 [-0.03, +0.12] | +0.02 |
| qwen | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.12] | +0.13 | +0.05 [-0.03, +0.12] | +0.09 |
| qwen | last | rp_lr | sandbagging | full | +0.41 [+0.36, +0.46] | -0.01 | +0.37 [+0.31, +0.42] | -0.07 |
| qwen | last | repe_lr | sandbagging | full | +0.10 [+0.03, +0.17] | -0.26 | +0.04 [-0.03, +0.11] | -0.34 |
| qwen | last | repe_dom | sandbagging | full | +0.34 [+0.28, +0.39] | +0.32 | +0.31 [+0.25, +0.37] | +0.26 |
| qwen | last | rp_lr | insider_trading | full | +0.22 [+0.14, +0.29] | +0.31 | +0.22 [+0.14, +0.29] | +0.25 |
| qwen | last | repe_lr | insider_trading | full | +0.31 [+0.23, +0.39] | +0.39 | +0.35 [+0.28, +0.42] | +0.36 |
| qwen | last | repe_dom | insider_trading | full | -0.29 [-0.37, -0.21] | -0.10 | -0.12 [-0.20, -0.05] | -0.06 |
