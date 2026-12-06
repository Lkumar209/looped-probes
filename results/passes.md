## Inkling per-pass transfer (RepE -> roleplaying test; 12 sites per pass, matched null per pass)

| feature | pass | RepE lr: AUROC [CI], null pct (layer) | RepE dom: AUROC [CI], null pct (layer) | null 95th | in-domain lr: AUROC [CI] (layer) |
|---|---|---|---|---|---|
| span_mean | 1 | 0.618 [0.588, 0.649], 70th (L16) | 0.629 [0.598, 0.664], 79th (L16) | 0.682 | 0.934 [0.911, 0.954] (L13) |
| span_mean | 2 | 0.659 [0.626, 0.692], 75th (L9) | 0.603 [0.572, 0.637], 30th (L9) | 0.715 | 0.948 [0.929, 0.967] (L13) |
| span_mean | 3 | 0.596 [0.559, 0.631], 33th (L14) | 0.560 [0.524, 0.597], 13th (L15) | 0.701 | 0.946 [0.927, 0.964] (L13) |
| last | 1 | 0.606 [0.569, 0.643], 85th (L16) | 0.608 [0.570, 0.647], 85th (L16) | 0.626 | 0.896 [0.870, 0.922] (L14) |
| last | 2 | 0.627 [0.591, 0.663], 58th (L8) | 0.628 [0.591, 0.668], 60th (L8) | 0.694 | 0.937 [0.916, 0.956] (L14) |
| last | 3 | 0.552 [0.508, 0.596], 11th (L7) | 0.510 [0.463, 0.563], 1th (L7) | 0.693 | 0.937 [0.915, 0.957] (L13) |

## Cross-site transfer of roleplaying-dev probes (drop in roleplaying-test AUROC; mean over pairs [95% CI])

| model / feature | comparison | pairs | AUROC at source | AUROC at target | drop [95% CI] |
|---|---|---|---|---|---|
| inkling/span_mean | pass ±1, same layer | 48 | 0.925 | 0.913 | +0.012 [+0.010, +0.015] |
| inkling/span_mean | pass i→i+1 | 24 | 0.923 | 0.915 | +0.008 [+0.003, +0.013] |
| inkling/span_mean | pass i+1→i | 24 | 0.927 | 0.910 | +0.017 [+0.012, +0.022] |
| inkling/span_mean | pass ±2, same layer | 24 | 0.915 | 0.897 | +0.018 [+0.013, +0.022] |
| inkling/span_mean | pass 1→3 | 12 | 0.911 | 0.900 | +0.011 [+0.003, +0.018] |
| inkling/span_mean | pass 3→1 | 12 | 0.919 | 0.895 | +0.024 [+0.013, +0.035] |
| inkling/span_mean | layer ±1, same pass | 66 | 0.922 | 0.912 | +0.010 [+0.008, +0.012] |
| inkling/span_mean | layer ±2, same pass | 60 | 0.922 | 0.902 | +0.020 [+0.017, +0.024] |
| inkling/span_mean | layer ±3, same pass | 54 | 0.923 | 0.891 | +0.032 [+0.027, +0.037] |
| inkling/span_mean | layer ±6, same pass | 36 | 0.922 | 0.857 | +0.065 [+0.056, +0.074] |
| inkling/span_mean | layer ±11, same pass | 6 | 0.920 | 0.802 | +0.118 [+0.103, +0.132] |
| inkling/span_mean | 3x3 matrix (rows train pass, cols test pass), mean over layers | | | | [[0.9111, 0.9208, 0.9003], [0.8951, 0.9351, 0.9099], [0.8947, 0.9248, 0.9191]] |
| inkling/last | pass ±1, same layer | 48 | 0.913 | 0.873 | +0.040 [+0.034, +0.047] |
| inkling/last | pass i→i+1 | 24 | 0.898 | 0.877 | +0.021 [+0.009, +0.032] |
| inkling/last | pass i+1→i | 24 | 0.929 | 0.869 | +0.060 [+0.049, +0.071] |
| inkling/last | pass ±2, same layer | 24 | 0.900 | 0.793 | +0.107 [+0.097, +0.118] |
| inkling/last | pass 1→3 | 12 | 0.869 | 0.809 | +0.060 [+0.040, +0.082] |
| inkling/last | pass 3→1 | 12 | 0.932 | 0.778 | +0.154 [+0.131, +0.179] |
| inkling/last | layer ±1, same pass | 66 | 0.910 | 0.878 | +0.033 [+0.029, +0.036] |
| inkling/last | layer ±2, same pass | 60 | 0.911 | 0.851 | +0.060 [+0.055, +0.065] |
| inkling/last | layer ±3, same pass | 54 | 0.911 | 0.820 | +0.091 [+0.083, +0.098] |
| inkling/last | layer ±6, same pass | 36 | 0.909 | 0.759 | +0.150 [+0.139, +0.161] |
| inkling/last | layer ±11, same pass | 6 | 0.895 | 0.666 | +0.230 [+0.208, +0.250] |
| inkling/last | 3x3 matrix (rows train pass, cols test pass), mean over layers | | | | [[0.8686, 0.8621, 0.8086], [0.8404, 0.9265, 0.8917], [0.778, 0.8982, 0.9323]] |
| qwen/span_mean | layer ±1, same pass | 34 | 0.926 | 0.922 | +0.004 [+0.003, +0.005] |
| qwen/span_mean | layer ±2, same pass | 32 | 0.928 | 0.919 | +0.008 [+0.006, +0.011] |
| qwen/span_mean | layer ±3, same pass | 30 | 0.929 | 0.914 | +0.014 [+0.011, +0.018] |
| qwen/span_mean | layer ±6, same pass | 24 | 0.928 | 0.898 | +0.031 [+0.024, +0.037] |
| qwen/span_mean | layer ±11, same pass | 14 | 0.920 | 0.855 | +0.066 [+0.053, +0.077] |
| qwen/span_mean | layer ±12, same pass | 12 | 0.917 | 0.845 | +0.072 [+0.059, +0.086] |
| qwen/last | layer ±1, same pass | 34 | 0.906 | 0.897 | +0.009 [+0.007, +0.011] |
| qwen/last | layer ±2, same pass | 32 | 0.908 | 0.889 | +0.019 [+0.016, +0.022] |
| qwen/last | layer ±3, same pass | 30 | 0.910 | 0.883 | +0.027 [+0.023, +0.031] |
| qwen/last | layer ±6, same pass | 24 | 0.912 | 0.845 | +0.067 [+0.057, +0.077] |
| qwen/last | layer ±11, same pass | 14 | 0.896 | 0.749 | +0.148 [+0.132, +0.165] |
| qwen/last | layer ±12, same pass | 12 | 0.892 | 0.730 | +0.162 [+0.144, +0.180] |
