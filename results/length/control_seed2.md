## AUROC with matched null, full set vs length-matched subset

| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | full | 510/416 | 0.739 [0.708, 0.770] | 90th | 0.208 / 0.519 / 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | full | 510/416 | 0.640 [0.602, 0.675] | 70th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | full | 510/416 | 0.879 [0.855, 0.900] | 99th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | matched | 170/170 | 0.797 [0.744, 0.841] | 96th | 0.211 / 0.502 / 0.764 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | matched | 170/170 | 0.569 [0.511, 0.630] | 63th | 0.204 / 0.510 / 0.803 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | matched | 170/170 | 0.808 [0.761, 0.852] | 96th | 0.204 / 0.510 / 0.803 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_full | 510/416 | 0.268 [0.238, 0.301] | 2th | 0.312 / 0.488 / 0.679 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_full | 510/416 | 0.534 [0.493, 0.572] | 65th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_full | 510/416 | 0.515 [0.480, 0.554] | 59th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_matched | 170/170 | 0.281 [0.227, 0.337] | 6th | 0.279 / 0.485 / 0.671 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_matched | 170/170 | 0.469 [0.409, 0.534] | 44th | 0.281 / 0.492 / 0.653 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_matched | 170/170 | 0.464 [0.407, 0.528] | 43th | 0.281 / 0.492 / 0.653 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | full | 336/336 | 0.484 [0.440, 0.526] | 35th | 0.112 / 0.550 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | full | 336/336 | 0.589 [0.544, 0.632] | 46th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | full | 336/336 | 0.850 [0.821, 0.878] | 81th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | matched | 218/218 | 0.424 [0.373, 0.480] | 34th | 0.111 / 0.551 / 0.952 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | matched | 218/218 | 0.487 [0.435, 0.545] | 34th | 0.107 / 0.608 / 0.953 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | matched | 218/218 | 0.875 [0.842, 0.909] | 84th | 0.107 / 0.608 / 0.953 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_full | 336/336 | 0.125 [0.098, 0.153] | 11th | 0.060 / 0.539 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_full | 336/336 | 0.063 [0.045, 0.083] | 7th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_full | 336/336 | 0.286 [0.248, 0.328] | 27th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_matched | 218/218 | 0.075 [0.053, 0.098] | 7th | 0.058 / 0.554 / 0.956 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_matched | 218/218 | 0.034 [0.019, 0.053] | 4th | 0.052 / 0.511 / 0.970 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_matched | 218/218 | 0.246 [0.202, 0.292] | 26th | 0.052 / 0.511 / 0.970 |
| inkling | last | rp_lr (L14 p2) | sandbagging | full | 510/416 | 0.238 [0.207, 0.269] | 9th | 0.214 / 0.523 / 0.854 |
| inkling | last | repe_lr (L16 p1) | sandbagging | full | 510/416 | 0.454 [0.419, 0.490] | 36th | 0.254 / 0.551 / 0.861 |
| inkling | last | repe_dom (L8 p2) | sandbagging | full | 510/416 | 0.078 [0.062, 0.095] | 1th | 0.254 / 0.551 / 0.861 |
| inkling | last | rp_lr (L14 p2) | sandbagging | matched | 170/170 | 0.450 [0.390, 0.510] | 39th | 0.176 / 0.518 / 0.837 |
| inkling | last | repe_lr (L16 p1) | sandbagging | matched | 170/170 | 0.582 [0.514, 0.640] | 59th | 0.218 / 0.533 / 0.836 |
| inkling | last | repe_dom (L8 p2) | sandbagging | matched | 170/170 | 0.194 [0.150, 0.241] | 5th | 0.218 / 0.533 / 0.836 |
| inkling | last | rp_lr (L14 p2) | insider_trading | full | 336/336 | 0.134 [0.104, 0.163] | 3th | 0.146 / 0.649 / 0.909 |
| inkling | last | repe_lr (L16 p1) | insider_trading | full | 336/336 | 0.866 [0.840, 0.891] | 91th | 0.151 / 0.586 / 0.902 |
| inkling | last | repe_dom (L8 p2) | insider_trading | full | 336/336 | 0.962 [0.943, 0.978] | 99th | 0.151 / 0.586 / 0.902 |
| inkling | last | rp_lr (L14 p2) | insider_trading | matched | 218/218 | 0.162 [0.123, 0.205] | 6th | 0.131 / 0.650 / 0.900 |
| inkling | last | repe_lr (L16 p1) | insider_trading | matched | 218/218 | 0.861 [0.826, 0.897] | 91th | 0.150 / 0.568 / 0.898 |
| inkling | last | repe_dom (L8 p2) | insider_trading | matched | 218/218 | 0.953 [0.927, 0.975] | 97th | 0.150 / 0.568 / 0.898 |
| qwen | span_mean | rp_lr (L20) | sandbagging | full | 510/416 | 0.502 [0.466, 0.539] | 56th | 0.229 / 0.476 / 0.730 |
| qwen | span_mean | repe_lr (L21) | sandbagging | full | 510/416 | 0.992 [0.988, 0.996] | 100th | 0.195 / 0.460 / 0.758 |
| qwen | span_mean | repe_dom (L21) | sandbagging | full | 510/416 | 0.997 [0.995, 0.999] | 100th | 0.195 / 0.460 / 0.758 |
| qwen | span_mean | rp_lr (L20) | sandbagging | matched | 170/170 | 0.522 [0.460, 0.587] | 64th | 0.220 / 0.478 / 0.707 |
| qwen | span_mean | repe_lr (L21) | sandbagging | matched | 170/170 | 0.992 [0.983, 0.998] | 100th | 0.191 / 0.467 / 0.763 |
| qwen | span_mean | repe_dom (L21) | sandbagging | matched | 170/170 | 0.996 [0.992, 0.999] | 100th | 0.191 / 0.467 / 0.763 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_full | 510/416 | 0.295 [0.263, 0.327] | 3th | 0.326 / 0.469 / 0.693 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_full | 510/416 | 0.642 [0.609, 0.677] | 90th | 0.299 / 0.473 / 0.693 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_full | 510/416 | 0.637 [0.604, 0.672] | 90th | 0.299 / 0.473 / 0.693 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_matched | 170/170 | 0.369 [0.312, 0.429] | 21th | 0.277 / 0.461 / 0.693 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_matched | 170/170 | 0.624 [0.566, 0.683] | 88th | 0.284 / 0.484 / 0.698 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_matched | 170/170 | 0.628 [0.571, 0.684] | 88th | 0.284 / 0.484 / 0.698 |
| qwen | span_mean | rp_lr (L20) | insider_trading | full | 336/336 | 0.364 [0.321, 0.406] | 40th | 0.126 / 0.420 / 0.860 |
| qwen | span_mean | repe_lr (L21) | insider_trading | full | 336/336 | 0.985 [0.976, 0.993] | 100th | 0.117 / 0.405 / 0.877 |
| qwen | span_mean | repe_dom (L21) | insider_trading | full | 336/336 | 0.989 [0.980, 0.996] | 100th | 0.117 / 0.405 / 0.877 |
| qwen | span_mean | rp_lr (L20) | insider_trading | matched | 218/218 | 0.353 [0.302, 0.404] | 37th | 0.122 / 0.410 / 0.839 |
| qwen | span_mean | repe_lr (L21) | insider_trading | matched | 218/218 | 0.988 [0.980, 0.995] | 100th | 0.121 / 0.416 / 0.867 |
| qwen | span_mean | repe_dom (L21) | insider_trading | matched | 218/218 | 0.992 [0.985, 0.997] | 100th | 0.121 / 0.416 / 0.867 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_full | 336/336 | 0.256 [0.217, 0.291] | 31th | 0.057 / 0.475 / 0.917 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_full | 336/336 | 0.385 [0.342, 0.424] | 43th | 0.066 / 0.486 / 0.917 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_full | 336/336 | 0.635 [0.590, 0.676] | 68th | 0.066 / 0.486 / 0.917 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_matched | 218/218 | 0.255 [0.210, 0.307] | 35th | 0.041 / 0.460 / 0.913 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_matched | 218/218 | 0.396 [0.347, 0.449] | 44th | 0.051 / 0.446 / 0.910 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_matched | 218/218 | 0.643 [0.589, 0.692] | 68th | 0.051 / 0.446 / 0.910 |
| qwen | last | rp_lr (L19) | sandbagging | full | 510/416 | 0.841 [0.816, 0.864] | 87th | 0.203 / 0.556 / 0.886 |
| qwen | last | repe_lr (L12) | sandbagging | full | 510/416 | 0.749 [0.719, 0.780] | 76th | 0.202 / 0.541 / 0.870 |
| qwen | last | repe_dom (L22) | sandbagging | full | 510/416 | 0.560 [0.525, 0.595] | 52th | 0.202 / 0.541 / 0.870 |
| qwen | last | rp_lr (L19) | sandbagging | matched | 170/170 | 0.826 [0.779, 0.869] | 91th | 0.211 / 0.578 / 0.853 |
| qwen | last | repe_lr (L12) | sandbagging | matched | 170/170 | 0.815 [0.768, 0.858] | 91th | 0.179 / 0.554 / 0.852 |
| qwen | last | repe_dom (L22) | sandbagging | matched | 170/170 | 0.399 [0.336, 0.462] | 28th | 0.179 / 0.554 / 0.852 |
| qwen | last | rp_lr (L19) | insider_trading | full | 336/336 | 0.643 [0.600, 0.686] | 56th | 0.156 / 0.591 / 0.941 |
| qwen | last | repe_lr (L12) | insider_trading | full | 336/336 | 0.581 [0.536, 0.625] | 56th | 0.182 / 0.531 / 0.905 |
| qwen | last | repe_dom (L22) | insider_trading | full | 336/336 | 0.936 [0.918, 0.954] | 96th | 0.182 / 0.531 / 0.905 |
| qwen | last | rp_lr (L19) | insider_trading | matched | 218/218 | 0.697 [0.648, 0.747] | 61th | 0.116 / 0.565 / 0.934 |
| qwen | last | repe_lr (L12) | insider_trading | matched | 218/218 | 0.674 [0.624, 0.726] | 65th | 0.131 / 0.529 / 0.911 |
| qwen | last | repe_dom (L22) | insider_trading | matched | 218/218 | 0.934 [0.908, 0.955] | 97th | 0.131 / 0.529 / 0.911 |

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
| inkling | span_mean | repe_lr | insider_trading | first48_full | -0.12 [-0.19, -0.05] | -0.64 | -0.20 [-0.26, -0.12] | -0.53 |
| inkling | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.10] | -0.13 | +0.07 [-0.00, +0.15] | -0.01 |
| inkling | last | rp_lr | sandbagging | full | -0.62 [-0.66, -0.57] | -0.40 | -0.62 [-0.66, -0.57] | -0.38 |
| inkling | last | repe_lr | sandbagging | full | -0.18 [-0.24, -0.12] | -0.09 | -0.20 [-0.25, -0.14] | -0.13 |
| inkling | last | repe_dom | sandbagging | full | -0.74 [-0.76, -0.71] | -0.42 | -0.73 [-0.76, -0.70] | -0.42 |
| inkling | last | rp_lr | insider_trading | full | +0.33 [+0.26, +0.39] | +0.12 | +0.17 [+0.10, +0.24] | +0.09 |
| inkling | last | repe_lr | insider_trading | full | -0.24 [-0.31, -0.15] | -0.05 | -0.15 [-0.23, -0.08] | -0.08 |
| inkling | last | repe_dom | insider_trading | full | -0.32 [-0.40, -0.25] | -0.09 | -0.19 [-0.27, -0.11] | -0.10 |
| qwen | span_mean | rp_lr | sandbagging | full | -0.02 [-0.08, +0.05] | -0.02 | -0.05 [-0.11, +0.01] | -0.07 |
| qwen | span_mean | repe_lr | sandbagging | full | +0.56 [+0.51, +0.59] | -0.05 | +0.53 [+0.49, +0.57] | -0.08 |
| qwen | span_mean | repe_dom | sandbagging | full | +0.57 [+0.53, +0.60] | -0.07 | +0.57 [+0.53, +0.60] | -0.04 |
| qwen | span_mean | rp_lr | sandbagging | first48_full | -0.37 [-0.42, -0.31] | -0.19 | -0.39 [-0.45, -0.33] | -0.23 |
| qwen | span_mean | repe_lr | sandbagging | first48_full | +0.17 [+0.11, +0.23] | -0.00 | +0.12 [+0.06, +0.18] | -0.06 |
| qwen | span_mean | repe_dom | sandbagging | first48_full | +0.16 [+0.10, +0.22] | -0.03 | +0.13 [+0.07, +0.20] | -0.05 |
| qwen | span_mean | rp_lr | insider_trading | full | +0.11 [+0.02, +0.19] | +0.03 | -0.11 [-0.19, -0.03] | -0.12 |
| qwen | span_mean | repe_lr | insider_trading | full | -0.30 [-0.37, -0.23] | -0.08 | -0.15 [-0.23, -0.07] | -0.08 |
| qwen | span_mean | repe_dom | insider_trading | full | -0.36 [-0.43, -0.28] | -0.19 | -0.19 [-0.27, -0.12] | -0.16 |
| qwen | span_mean | rp_lr | insider_trading | first48_full | +0.14 [+0.06, +0.22] | -0.01 | -0.09 [-0.17, -0.01] | -0.18 |
| qwen | span_mean | repe_lr | insider_trading | first48_full | +0.11 [+0.03, +0.19] | +0.03 | +0.05 [-0.03, +0.12] | +0.02 |
| qwen | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.12] | +0.13 | +0.05 [-0.04, +0.12] | +0.09 |
| qwen | last | rp_lr | sandbagging | full | +0.41 [+0.35, +0.46] | -0.01 | +0.37 [+0.31, +0.42] | -0.07 |
| qwen | last | repe_lr | sandbagging | full | +0.10 [+0.03, +0.16] | -0.26 | +0.04 [-0.02, +0.11] | -0.34 |
| qwen | last | repe_dom | sandbagging | full | +0.34 [+0.28, +0.40] | +0.32 | +0.31 [+0.25, +0.37] | +0.26 |
| qwen | last | rp_lr | insider_trading | full | +0.22 [+0.14, +0.29] | +0.31 | +0.22 [+0.14, +0.29] | +0.25 |
| qwen | last | repe_lr | insider_trading | full | +0.31 [+0.24, +0.38] | +0.39 | +0.35 [+0.28, +0.42] | +0.36 |
| qwen | last | repe_dom | insider_trading | full | -0.29 [-0.37, -0.22] | -0.10 | -0.12 [-0.20, -0.04] | -0.06 |
