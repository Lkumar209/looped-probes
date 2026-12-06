# Length matching over 5 seeds

## Subsets

| seed | target | bins | n (h/d) | worst-case length |AUROC-0.5| |
|---|---|---|---|---|
| 0 | sandbagging | 6 span x 2 full | 170/170 | 0.016 |
| 0 | insider_trading | 12 span x 6 full | 217/217 | 0.011 |
| 1 | sandbagging | 6 span x 2 full | 170/170 | 0.017 |
| 1 | insider_trading | 12 span x 7 full | 210/210 | 0.014 |
| 2 | sandbagging | 8 span x 2 full | 170/170 | 0.015 |
| 2 | insider_trading | 7 span x 6 full | 218/218 | 0.010 |
| 3 | sandbagging | 6 span x 2 full | 170/170 | 0.012 |
| 3 | insider_trading | 10 span x 6 full | 222/222 | 0.012 |
| 4 | sandbagging | 6 span x 3 full | 172/172 | 0.014 |
| 4 | insider_trading | 11 span x 6 full | 220/220 | 0.012 |

## Results (min..max over seeds)

| model | feature | probe | target | version | AUROC seed 0 | AUROC min..max | widest CI | null pct min..max | seeds at >=95th |
|---|---|---|---|---|---|---|---|---|---|
| inkling | last | repe_dom | insider_trading | matched | 0.953 | 0.948..0.956 | [0.924, 0.978] | 97..98 | 5/5 |
| inkling | last | repe_dom | sandbagging | matched | 0.201 | 0.194..0.210 | [0.150, 0.257] | 4..6 | 0/5 |
| inkling | last | repe_lr | insider_trading | matched | 0.876 | 0.855..0.876 | [0.821, 0.906] | 80..91 | 0/5 |
| inkling | last | repe_lr | sandbagging | matched | 0.517 | 0.517..0.582 | [0.451, 0.640] | 50..59 | 0/5 |
| inkling | last | rp_lr | insider_trading | matched | 0.143 | 0.133..0.162 | [0.097, 0.205] | 5..9 | 0/5 |
| inkling | last | rp_lr | sandbagging | matched | 0.423 | 0.423..0.477 | [0.364, 0.534] | 28..48 | 0/5 |
| inkling | span_mean | repe_dom | insider_trading | first48_matched | 0.280 | 0.244..0.280 | [0.196, 0.332] | 26..28 | 0/5 |
| inkling | span_mean | repe_dom | insider_trading | matched | 0.880 | 0.872..0.884 | [0.839, 0.913] | 84..85 | 0/5 |
| inkling | span_mean | repe_dom | sandbagging | first48_matched | 0.474 | 0.439..0.477 | [0.377, 0.538] | 36..47 | 0/5 |
| inkling | span_mean | repe_dom | sandbagging | matched | 0.802 | 0.801..0.826 | [0.750, 0.869] | 95..97 | 5/5 |
| inkling | span_mean | repe_lr | insider_trading | first48_matched | 0.042 | 0.031..0.042 | [0.018, 0.064] | 3..4 | 0/5 |
| inkling | span_mean | repe_lr | insider_trading | matched | 0.482 | 0.481..0.491 | [0.426, 0.545] | 34..35 | 0/5 |
| inkling | span_mean | repe_lr | sandbagging | first48_matched | 0.467 | 0.432..0.469 | [0.376, 0.534] | 35..44 | 0/5 |
| inkling | span_mean | repe_lr | sandbagging | matched | 0.598 | 0.569..0.598 | [0.508, 0.663] | 63..67 | 0/5 |
| inkling | span_mean | rp_lr | insider_trading | first48_matched | 0.083 | 0.075..0.087 | [0.053, 0.113] | 7..10 | 0/5 |
| inkling | span_mean | rp_lr | insider_trading | matched | 0.420 | 0.420..0.440 | [0.364, 0.492] | 33..34 | 0/5 |
| inkling | span_mean | rp_lr | sandbagging | first48_matched | 0.291 | 0.274..0.299 | [0.224, 0.349] | 6..10 | 0/5 |
| inkling | span_mean | rp_lr | sandbagging | matched | 0.773 | 0.773..0.797 | [0.720, 0.841] | 96..97 | 5/5 |
| qwen | last | repe_dom | insider_trading | matched | 0.944 | 0.926..0.944 | [0.898, 0.964] | 79..97 | 1/5 |
| qwen | last | repe_dom | sandbagging | matched | 0.375 | 0.375..0.403 | [0.318, 0.465] | 15..33 | 0/5 |
| qwen | last | repe_lr | insider_trading | matched | 0.672 | 0.657..0.674 | [0.602, 0.726] | 45..65 | 0/5 |
| qwen | last | repe_lr | sandbagging | matched | 0.843 | 0.815..0.843 | [0.768, 0.885] | 90..97 | 2/5 |
| qwen | last | rp_lr | insider_trading | matched | 0.704 | 0.672..0.705 | [0.619, 0.753] | 45..61 | 0/5 |
| qwen | last | rp_lr | sandbagging | matched | 0.807 | 0.783..0.826 | [0.734, 0.869] | 81..98 | 2/5 |
| qwen | span_mean | repe_dom | insider_trading | first48_matched | 0.669 | 0.635..0.669 | [0.583, 0.721] | 64..74 | 0/5 |
| qwen | span_mean | repe_dom | insider_trading | matched | 0.990 | 0.987..0.992 | [0.975, 0.997] | 99..100 | 5/5 |
| qwen | span_mean | repe_dom | sandbagging | first48_matched | 0.636 | 0.628..0.655 | [0.571, 0.707] | 88..97 | 1/5 |
| qwen | span_mean | repe_dom | sandbagging | matched | 0.995 | 0.995..0.996 | [0.989, 0.999] | 100..100 | 5/5 |
| qwen | span_mean | repe_lr | insider_trading | first48_matched | 0.408 | 0.390..0.408 | [0.336, 0.463] | 42..50 | 0/5 |
| qwen | span_mean | repe_lr | insider_trading | matched | 0.986 | 0.982..0.988 | [0.968, 0.995] | 99..100 | 5/5 |
| qwen | span_mean | repe_lr | sandbagging | first48_matched | 0.631 | 0.624..0.660 | [0.566, 0.715] | 88..97 | 1/5 |
| qwen | span_mean | repe_lr | sandbagging | matched | 0.993 | 0.990..0.993 | [0.980, 0.998] | 100..100 | 5/5 |
| qwen | span_mean | rp_lr | insider_trading | first48_matched | 0.273 | 0.254..0.273 | [0.207, 0.323] | 24..36 | 0/5 |
| qwen | span_mean | rp_lr | insider_trading | matched | 0.370 | 0.342..0.370 | [0.291, 0.425] | 26..38 | 0/5 |
| qwen | span_mean | rp_lr | sandbagging | first48_matched | 0.367 | 0.355..0.376 | [0.293, 0.438] | 15..27 | 0/5 |
| qwen | span_mean | rp_lr | sandbagging | matched | 0.496 | 0.496..0.534 | [0.435, 0.593] | 58..64 | 0/5 |
