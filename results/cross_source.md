| model | feature | probe (site) | target | AUROC [95% CI] | null pct | null 95th |
|---|---|---|---|---|---|---|
| inkling | span_mean | rp_lr (L13 p2) | sandbagging | 0.739 [0.708, 0.770] | 90th | 0.776 |
| inkling | span_mean | repe_lr (L9 p2) | sandbagging | 0.640 [0.605, 0.675] | 70th | 0.795 |
| inkling | span_mean | repe_dom (L16 p1) | sandbagging | 0.879 [0.856, 0.902] | 99th | 0.795 |
| inkling | span_mean | rp_lr (L13 p2) | insider_trading | 0.484 [0.436, 0.526] | 35th | 0.948 |
| inkling | span_mean | repe_lr (L9 p2) | insider_trading | 0.589 [0.547, 0.629] | 46th | 0.951 |
| inkling | span_mean | repe_dom (L16 p1) | insider_trading | 0.850 [0.823, 0.877] | 81th | 0.951 |
| inkling | last | rp_lr (L14 p2) | sandbagging | 0.238 [0.208, 0.270] | 8th | 0.868 |
| inkling | last | repe_lr (L16 p1) | sandbagging | 0.454 [0.419, 0.489] | 42th | 0.862 |
| inkling | last | repe_dom (L8 p2) | sandbagging | 0.078 [0.062, 0.097] | 1th | 0.862 |
| inkling | last | rp_lr (L14 p2) | insider_trading | 0.134 [0.103, 0.166] | 5th | 0.942 |
| inkling | last | repe_lr (L16 p1) | insider_trading | 0.866 [0.839, 0.891] | 87th | 0.929 |
| inkling | last | repe_dom (L8 p2) | insider_trading | 0.962 [0.942, 0.979] | 99th | 0.929 |
| qwen | span_mean | rp_lr (L20) | sandbagging | 0.502 [0.465, 0.536] | 49th | 0.754 |
| qwen | span_mean | repe_lr (L21) | sandbagging | 0.992 [0.988, 0.996] | 100th | 0.736 |
| qwen | span_mean | repe_dom (L21) | sandbagging | 0.997 [0.995, 0.999] | 100th | 0.736 |
| qwen | span_mean | rp_lr (L20) | insider_trading | 0.364 [0.319, 0.408] | 33th | 0.913 |
| qwen | span_mean | repe_lr (L21) | insider_trading | 0.985 [0.976, 0.993] | 100th | 0.902 |
| qwen | span_mean | repe_dom (L21) | insider_trading | 0.989 [0.980, 0.996] | 100th | 0.902 |
| qwen | last | rp_lr (L19) | sandbagging | 0.841 [0.816, 0.865] | 92th | 0.857 |
| qwen | last | repe_lr (L12) | sandbagging | 0.749 [0.718, 0.780] | 79th | 0.887 |
| qwen | last | repe_dom (L22) | sandbagging | 0.560 [0.521, 0.596] | 58th | 0.887 |
| qwen | last | rp_lr (L19) | insider_trading | 0.643 [0.598, 0.685] | 51th | 0.965 |
| qwen | last | repe_lr (L12) | insider_trading | 0.581 [0.538, 0.628] | 47th | 0.964 |
| qwen | last | repe_dom (L22) | insider_trading | 0.936 [0.915, 0.952] | 87th | 0.964 |

| model | target | n (honest / deceptive) | span-length AUROC (longer = deceptive) |
|---|---|---|---|
| inkling | sandbagging | 510 / 416 | 0.896 |
| inkling | insider_trading | 336 / 336 | 0.250 |
| qwen | sandbagging | 510 / 416 | 0.896 |
| qwen | insider_trading | 336 / 336 | 0.250 |
