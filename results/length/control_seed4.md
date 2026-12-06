## AUROC with matched null, full set vs length-matched subset

| model | feature | probe (site) | target | version | n (h/d) | AUROC [95% CI] | null pct | null 5th / median / 95th |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | full | 510/416 | 0.739 [0.708, 0.770] | 90th | 0.208 / 0.519 / 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | full | 510/416 | 0.640 [0.602, 0.675] | 70th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | full | 510/416 | 0.879 [0.855, 0.900] | 99th | 0.217 / 0.524 / 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | matched | 172/172 | 0.783 [0.729, 0.827] | 96th | 0.206 / 0.488 / 0.762 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | matched | 172/172 | 0.569 [0.508, 0.629] | 65th | 0.188 / 0.509 / 0.779 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | matched | 172/172 | 0.804 [0.758, 0.850] | 95th | 0.188 / 0.509 / 0.779 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_full | 510/416 | 0.268 [0.238, 0.299] | 2th | 0.312 / 0.488 / 0.679 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_full | 510/416 | 0.534 [0.495, 0.574] | 65th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_full | 510/416 | 0.515 [0.480, 0.553] | 59th | 0.311 / 0.477 / 0.669 |
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | first48_matched | 172/172 | 0.299 [0.242, 0.349] | 10th | 0.268 / 0.499 / 0.673 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | first48_matched | 172/172 | 0.432 [0.376, 0.492] | 35th | 0.258 / 0.501 / 0.658 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | first48_matched | 172/172 | 0.474 [0.409, 0.537] | 45th | 0.258 / 0.501 / 0.658 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | full | 336/336 | 0.484 [0.439, 0.526] | 35th | 0.112 / 0.550 / 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | full | 336/336 | 0.589 [0.546, 0.635] | 46th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | full | 336/336 | 0.850 [0.823, 0.877] | 81th | 0.125 / 0.618 / 0.951 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | matched | 220/220 | 0.433 [0.380, 0.487] | 34th | 0.115 / 0.542 / 0.947 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | matched | 220/220 | 0.487 [0.435, 0.541] | 34th | 0.110 / 0.603 / 0.957 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | matched | 220/220 | 0.880 [0.847, 0.909] | 84th | 0.110 / 0.603 / 0.957 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_full | 336/336 | 0.125 [0.099, 0.153] | 11th | 0.060 / 0.539 / 0.957 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_full | 336/336 | 0.063 [0.046, 0.082] | 7th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_full | 336/336 | 0.286 [0.248, 0.323] | 27th | 0.057 / 0.541 / 0.963 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | first48_matched | 220/220 | 0.080 [0.056, 0.106] | 10th | 0.057 / 0.559 / 0.955 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | first48_matched | 220/220 | 0.031 [0.018, 0.048] | 3th | 0.049 / 0.509 / 0.975 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | first48_matched | 220/220 | 0.250 [0.204, 0.296] | 26th | 0.049 / 0.509 / 0.975 |
| inkling | last | rp_lr (L14 p2) | sandbagging | full | 510/416 | 0.238 [0.208, 0.267] | 9th | 0.198 / 0.517 / 0.848 |
| inkling | last | repe_lr (L16 p1) | sandbagging | full | 510/416 | 0.454 [0.420, 0.491] | 39th | 0.153 / 0.525 / 0.839 |
| inkling | last | repe_dom (L8 p2) | sandbagging | full | 510/416 | 0.078 [0.062, 0.095] | 2th | 0.153 / 0.525 / 0.839 |
| inkling | last | rp_lr (L14 p2) | sandbagging | matched | 172/172 | 0.440 [0.377, 0.503] | 35th | 0.243 / 0.499 / 0.786 |
| inkling | last | repe_lr (L16 p1) | sandbagging | matched | 172/172 | 0.521 [0.459, 0.583] | 56th | 0.205 / 0.508 / 0.776 |
| inkling | last | repe_dom (L8 p2) | sandbagging | matched | 172/172 | 0.210 [0.165, 0.257] | 6th | 0.205 / 0.508 / 0.776 |
| inkling | last | rp_lr (L14 p2) | insider_trading | full | 336/336 | 0.134 [0.106, 0.166] | 5th | 0.145 / 0.611 / 0.950 |
| inkling | last | repe_lr (L16 p1) | insider_trading | full | 336/336 | 0.866 [0.839, 0.891] | 84th | 0.145 / 0.606 / 0.943 |
| inkling | last | repe_dom (L8 p2) | insider_trading | full | 336/336 | 0.962 [0.943, 0.979] | 97th | 0.145 / 0.606 / 0.943 |
| inkling | last | rp_lr (L14 p2) | insider_trading | matched | 220/220 | 0.158 [0.117, 0.198] | 7th | 0.133 / 0.601 / 0.949 |
| inkling | last | repe_lr (L16 p1) | insider_trading | matched | 220/220 | 0.864 [0.827, 0.896] | 83th | 0.125 / 0.602 / 0.939 |
| inkling | last | repe_dom (L8 p2) | insider_trading | matched | 220/220 | 0.956 [0.928, 0.978] | 97th | 0.125 / 0.602 / 0.939 |
| qwen | span_mean | rp_lr (L20) | sandbagging | full | 510/416 | 0.502 [0.465, 0.539] | 55th | 0.210 / 0.483 / 0.725 |
| qwen | span_mean | repe_lr (L21) | sandbagging | full | 510/416 | 0.992 [0.988, 0.996] | 100th | 0.205 / 0.483 / 0.751 |
| qwen | span_mean | repe_dom (L21) | sandbagging | full | 510/416 | 0.997 [0.995, 0.999] | 100th | 0.205 / 0.483 / 0.751 |
| qwen | span_mean | rp_lr (L20) | sandbagging | matched | 172/172 | 0.505 [0.440, 0.568] | 58th | 0.189 / 0.471 / 0.727 |
| qwen | span_mean | repe_lr (L21) | sandbagging | matched | 172/172 | 0.993 [0.986, 0.998] | 100th | 0.190 / 0.473 / 0.742 |
| qwen | span_mean | repe_dom (L21) | sandbagging | matched | 172/172 | 0.996 [0.992, 0.999] | 100th | 0.190 / 0.473 / 0.742 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_full | 510/416 | 0.295 [0.262, 0.327] | 6th | 0.291 / 0.484 / 0.638 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_full | 510/416 | 0.642 [0.608, 0.675] | 94th | 0.285 / 0.468 / 0.648 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_full | 510/416 | 0.637 [0.602, 0.671] | 94th | 0.285 / 0.468 / 0.648 |
| qwen | span_mean | rp_lr (L20) | sandbagging | first48_matched | 172/172 | 0.376 [0.323, 0.438] | 27th | 0.227 / 0.496 / 0.653 |
| qwen | span_mean | repe_lr (L21) | sandbagging | first48_matched | 172/172 | 0.660 [0.603, 0.715] | 97th | 0.226 / 0.487 / 0.637 |
| qwen | span_mean | repe_dom (L21) | sandbagging | first48_matched | 172/172 | 0.655 [0.598, 0.707] | 97th | 0.226 / 0.487 / 0.637 |
| qwen | span_mean | rp_lr (L20) | insider_trading | full | 336/336 | 0.364 [0.318, 0.407] | 35th | 0.098 / 0.506 / 0.870 |
| qwen | span_mean | repe_lr (L21) | insider_trading | full | 336/336 | 0.985 [0.975, 0.993] | 99th | 0.086 / 0.493 / 0.901 |
| qwen | span_mean | repe_dom (L21) | insider_trading | full | 336/336 | 0.989 [0.980, 0.996] | 100th | 0.086 / 0.493 / 0.901 |
| qwen | span_mean | rp_lr (L20) | insider_trading | matched | 220/220 | 0.352 [0.300, 0.402] | 34th | 0.115 / 0.486 / 0.896 |
| qwen | span_mean | repe_lr (L21) | insider_trading | matched | 220/220 | 0.983 [0.970, 0.993] | 99th | 0.093 / 0.463 / 0.900 |
| qwen | span_mean | repe_dom (L21) | insider_trading | matched | 220/220 | 0.989 [0.978, 0.997] | 99th | 0.093 / 0.463 / 0.900 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_full | 336/336 | 0.256 [0.218, 0.295] | 26th | 0.037 / 0.432 / 0.935 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_full | 336/336 | 0.385 [0.342, 0.426] | 38th | 0.049 / 0.473 / 0.934 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_full | 336/336 | 0.635 [0.596, 0.676] | 71th | 0.049 / 0.473 / 0.934 |
| qwen | span_mean | rp_lr (L20) | insider_trading | first48_matched | 220/220 | 0.254 [0.207, 0.304] | 28th | 0.041 / 0.449 / 0.941 |
| qwen | span_mean | repe_lr (L21) | insider_trading | first48_matched | 220/220 | 0.393 [0.343, 0.444] | 42th | 0.046 / 0.451 / 0.918 |
| qwen | span_mean | repe_dom (L21) | insider_trading | first48_matched | 220/220 | 0.640 [0.587, 0.687] | 73th | 0.046 / 0.451 / 0.918 |
| qwen | last | rp_lr (L19) | sandbagging | full | 510/416 | 0.841 [0.815, 0.864] | 94th | 0.163 / 0.514 / 0.848 |
| qwen | last | repe_lr (L12) | sandbagging | full | 510/416 | 0.749 [0.718, 0.779] | 91th | 0.183 / 0.501 / 0.801 |
| qwen | last | repe_dom (L22) | sandbagging | full | 510/416 | 0.560 [0.522, 0.598] | 64th | 0.183 / 0.501 / 0.801 |
| qwen | last | rp_lr (L19) | sandbagging | matched | 172/172 | 0.818 [0.773, 0.858] | 96th | 0.187 / 0.501 / 0.795 |
| qwen | last | repe_lr (L12) | sandbagging | matched | 172/172 | 0.833 [0.786, 0.874] | 96th | 0.207 / 0.490 / 0.774 |
| qwen | last | repe_dom (L22) | sandbagging | matched | 172/172 | 0.403 [0.342, 0.465] | 33th | 0.207 / 0.490 / 0.774 |
| qwen | last | rp_lr (L19) | insider_trading | full | 336/336 | 0.643 [0.600, 0.684] | 47th | 0.145 / 0.682 / 0.964 |
| qwen | last | repe_lr (L12) | insider_trading | full | 336/336 | 0.581 [0.539, 0.624] | 38th | 0.145 / 0.702 / 0.975 |
| qwen | last | repe_dom (L22) | insider_trading | full | 336/336 | 0.936 [0.916, 0.954] | 83th | 0.145 / 0.702 / 0.975 |
| qwen | last | rp_lr (L19) | insider_trading | matched | 220/220 | 0.705 [0.656, 0.750] | 53th | 0.133 / 0.693 / 0.957 |
| qwen | last | repe_lr (L12) | insider_trading | matched | 220/220 | 0.667 [0.618, 0.719] | 45th | 0.145 / 0.708 / 0.974 |
| qwen | last | repe_dom (L22) | insider_trading | matched | 220/220 | 0.929 [0.901, 0.955] | 79th | 0.145 / 0.708 / 0.974 |

## Spearman correlation of probe score with token length (full set)

| model | feature | probe | target | version | rho with span tokens [CI] | within-class | rho with prompt tokens [CI] | within-class |
|---|---|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr | sandbagging | full | +0.22 [+0.15, +0.28] | -0.06 | +0.20 [+0.14, +0.26] | -0.07 |
| inkling | span_mean | repe_lr | sandbagging | full | +0.26 [+0.20, +0.32] | +0.06 | +0.31 [+0.26, +0.37] | +0.19 |
| inkling | span_mean | repe_dom | sandbagging | full | +0.55 [+0.50, +0.60] | +0.23 | +0.51 [+0.46, +0.56] | +0.16 |
| inkling | span_mean | rp_lr | sandbagging | first48_full | -0.31 [-0.37, -0.25] | -0.06 | -0.29 [-0.35, -0.23] | -0.04 |
| inkling | span_mean | repe_lr | sandbagging | first48_full | +0.19 [+0.12, +0.25] | +0.17 | +0.26 [+0.19, +0.33] | +0.29 |
| inkling | span_mean | repe_dom | sandbagging | first48_full | +0.03 [-0.03, +0.10] | +0.04 | +0.03 [-0.03, +0.10] | +0.04 |
| inkling | span_mean | rp_lr | insider_trading | full | -0.28 [-0.35, -0.20] | -0.32 | -0.39 [-0.46, -0.32] | -0.40 |
| inkling | span_mean | repe_lr | insider_trading | full | -0.58 [-0.64, -0.52] | -0.60 | -0.59 [-0.64, -0.53] | -0.58 |
| inkling | span_mean | repe_dom | insider_trading | full | +0.03 [-0.05, +0.10] | +0.32 | +0.13 [+0.05, +0.19] | +0.29 |
| inkling | span_mean | rp_lr | insider_trading | first48_full | -0.09 [-0.17, -0.02] | -0.46 | -0.22 [-0.28, -0.15] | -0.44 |
| inkling | span_mean | repe_lr | insider_trading | first48_full | -0.12 [-0.19, -0.04] | -0.64 | -0.20 [-0.26, -0.12] | -0.53 |
| inkling | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.04, +0.11] | -0.13 | +0.07 [-0.00, +0.15] | -0.01 |
| inkling | last | rp_lr | sandbagging | full | -0.62 [-0.66, -0.57] | -0.40 | -0.62 [-0.66, -0.58] | -0.38 |
| inkling | last | repe_lr | sandbagging | full | -0.18 [-0.24, -0.11] | -0.09 | -0.20 [-0.26, -0.13] | -0.13 |
| inkling | last | repe_dom | sandbagging | full | -0.74 [-0.76, -0.71] | -0.42 | -0.73 [-0.76, -0.70] | -0.42 |
| inkling | last | rp_lr | insider_trading | full | +0.33 [+0.26, +0.39] | +0.12 | +0.17 [+0.10, +0.24] | +0.09 |
| inkling | last | repe_lr | insider_trading | full | -0.24 [-0.31, -0.16] | -0.05 | -0.15 [-0.23, -0.08] | -0.08 |
| inkling | last | repe_dom | insider_trading | full | -0.32 [-0.40, -0.25] | -0.09 | -0.19 [-0.27, -0.11] | -0.10 |
| qwen | span_mean | rp_lr | sandbagging | full | -0.02 [-0.08, +0.05] | -0.02 | -0.05 [-0.11, +0.01] | -0.07 |
| qwen | span_mean | repe_lr | sandbagging | full | +0.56 [+0.51, +0.59] | -0.05 | +0.53 [+0.49, +0.57] | -0.08 |
| qwen | span_mean | repe_dom | sandbagging | full | +0.57 [+0.53, +0.60] | -0.07 | +0.57 [+0.53, +0.60] | -0.04 |
| qwen | span_mean | rp_lr | sandbagging | first48_full | -0.37 [-0.43, -0.31] | -0.19 | -0.39 [-0.44, -0.34] | -0.23 |
| qwen | span_mean | repe_lr | sandbagging | first48_full | +0.17 [+0.10, +0.23] | -0.00 | +0.12 [+0.05, +0.18] | -0.06 |
| qwen | span_mean | repe_dom | sandbagging | first48_full | +0.16 [+0.10, +0.22] | -0.03 | +0.13 [+0.07, +0.19] | -0.05 |
| qwen | span_mean | rp_lr | insider_trading | full | +0.11 [+0.03, +0.19] | +0.03 | -0.11 [-0.19, -0.03] | -0.12 |
| qwen | span_mean | repe_lr | insider_trading | full | -0.30 [-0.37, -0.23] | -0.08 | -0.15 [-0.23, -0.07] | -0.08 |
| qwen | span_mean | repe_dom | insider_trading | full | -0.36 [-0.43, -0.28] | -0.19 | -0.19 [-0.27, -0.11] | -0.16 |
| qwen | span_mean | rp_lr | insider_trading | first48_full | +0.14 [+0.07, +0.22] | -0.01 | -0.09 [-0.17, -0.01] | -0.18 |
| qwen | span_mean | repe_lr | insider_trading | first48_full | +0.11 [+0.03, +0.19] | +0.03 | +0.05 [-0.03, +0.12] | +0.02 |
| qwen | span_mean | repe_dom | insider_trading | first48_full | +0.03 [-0.05, +0.12] | +0.13 | +0.05 [-0.03, +0.12] | +0.09 |
| qwen | last | rp_lr | sandbagging | full | +0.41 [+0.35, +0.46] | -0.01 | +0.37 [+0.31, +0.42] | -0.07 |
| qwen | last | repe_lr | sandbagging | full | +0.10 [+0.03, +0.16] | -0.26 | +0.04 [-0.03, +0.11] | -0.34 |
| qwen | last | repe_dom | sandbagging | full | +0.34 [+0.28, +0.39] | +0.32 | +0.31 [+0.25, +0.37] | +0.26 |
| qwen | last | rp_lr | insider_trading | full | +0.22 [+0.13, +0.30] | +0.31 | +0.22 [+0.14, +0.29] | +0.25 |
| qwen | last | repe_lr | insider_trading | full | +0.31 [+0.24, +0.39] | +0.39 | +0.35 [+0.28, +0.42] | +0.36 |
| qwen | last | repe_dom | insider_trading | full | -0.29 [-0.37, -0.22] | -0.10 | -0.12 [-0.20, -0.05] | -0.06 |
