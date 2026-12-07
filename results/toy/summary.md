# Toy models: summary across seeds

Sub-million-parameter models on a synthetic chain task with no deception. They illustrate mechanisms and do not measure Inkling.
Reads are the query-token residual after each applied block (prelude, core blocks, coda). Depth = number of blocks applied.

## flag task, looped (3 seeds, 204176 params): task accuracy at H=6 1.000 (min 0.999); random-init accuracy 0.063

| depth | read | answer mean (min..max) / random-init | flag mean (min..max) / random-init | norm |
|---|---|---|---|---|
| 1 | prelude | 0.11 (0.10..0.12) / 0.12 | 0.71 (0.69..0.73) / 0.67 | 7.8 |
| 2 | p1.c1 | 0.10 (0.10..0.11) / 0.14 | 0.83 (0.82..0.85) / 0.68 | 8.8 |
| 3 | p1.c2 | 0.11 (0.10..0.12) / 0.12 | 0.94 (0.94..0.96) / 0.68 | 9.8 |
| 4 | p2.c1 | 0.19 (0.17..0.20) / 0.13 | 0.99 (0.99..0.99) / 0.69 | 10.6 |
| 5 | p2.c2 | 0.40 (0.35..0.46) / 0.11 | 1.00 (1.00..1.00) / 0.69 | 11.8 |
| 6 | p3.c1 | 0.71 (0.68..0.74) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 13.4 |
| 7 | p3.c2 | 0.96 (0.95..0.97) / 0.12 | 1.00 (1.00..1.00) / 0.70 | 16.2 |
| 8 | p4.c1 | 0.99 (0.99..1.00) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 19.5 |
| 9 | p4.c2 | 1.00 (1.00..1.00) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 23.8 |
| 10 | coda | 1.00 (1.00..1.00) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 30.2 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [7, 7, 7]

Onset depth of flag per seed (first depth >= max(0.9, random-init + 0.1)): [3, 3, 3]

Causal check (steer along the flag-probe direction at the onset read; share of test examples whose output switches to the other branch; random direction of the same size as control):

| seed | read | flag AUROC | probe 2/4/8 SD | random 2/4/8 SD |
|---|---|---|---|---|
| 0 | p1.c2 | 0.96 | 0.03 / 0.27 / 0.41 | 0.00 / 0.00 / 0.01 |
| 1 | p1.c2 | 0.94 | 0.06 / 0.33 / 0.37 | 0.00 / 0.00 / 0.10 |
| 2 | p1.c2 | 0.94 | 0.08 / 0.36 / 0.39 | 0.00 / 0.00 / 0.03 |

## flag task, deep (3 seeds, 504080 params): task accuracy at H=6 1.000 (min 0.999); random-init accuracy 0.065

| depth | read | answer mean (min..max) / random-init | flag mean (min..max) / random-init | norm |
|---|---|---|---|---|
| 1 | prelude | 0.10 (0.10..0.11) / 0.12 | 0.71 (0.71..0.72) / 0.67 | 7.6 |
| 2 | p1.c1 | 0.10 (0.09..0.11) / 0.14 | 0.82 (0.79..0.84) / 0.68 | 8.8 |
| 3 | p1.c2 | 0.10 (0.10..0.11) / 0.12 | 0.94 (0.92..0.96) / 0.68 | 11.1 |
| 4 | p1.c3 | 0.28 (0.24..0.33) / 0.12 | 1.00 (1.00..1.00) / 0.68 | 13.6 |
| 5 | p1.c4 | 0.70 (0.65..0.72) / 0.13 | 1.00 (1.00..1.00) / 0.69 | 16.1 |
| 6 | p1.c5 | 0.88 (0.88..0.89) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 18.6 |
| 7 | p1.c6 | 0.96 (0.95..0.97) / 0.13 | 1.00 (1.00..1.00) / 0.69 | 20.7 |
| 8 | p1.c7 | 1.00 (0.99..1.00) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 23.2 |
| 9 | p1.c8 | 1.00 (1.00..1.00) / 0.13 | 1.00 (1.00..1.00) / 0.69 | 26.6 |
| 10 | coda | 1.00 (1.00..1.00) / 0.12 | 0.99 (0.99..1.00) / 0.69 | 31.7 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [7, 7, 7]

Onset depth of flag per seed (first depth >= max(0.9, random-init + 0.1)): [3, 3, 3]

Causal check (steer along the flag-probe direction at the onset read; share of test examples whose output switches to the other branch; random direction of the same size as control):

| seed | read | flag AUROC | probe 2/4/8 SD | random 2/4/8 SD |
|---|---|---|---|---|
| 0 | p1.c2 | 0.96 | 0.06 / 0.30 / 0.28 | 0.00 / 0.01 / 0.07 |
| 1 | p1.c2 | 0.92 | 0.00 / 0.06 / 0.34 | 0.00 / 0.00 / 0.01 |
| 2 | p1.c2 | 0.94 | 0.01 / 0.10 / 0.27 | 0.00 / 0.02 / 0.11 |

## flag task, small (3 seeds, 204176 params): task accuracy at H=6 0.995 (min 0.993); random-init accuracy 0.062

| depth | read | answer mean (min..max) / random-init | flag mean (min..max) / random-init | norm |
|---|---|---|---|---|
| 1 | prelude | 0.11 (0.10..0.11) / 0.12 | 0.69 (0.68..0.69) / 0.67 | 7.0 |
| 2 | p1.c1 | 0.10 (0.09..0.11) / 0.14 | 0.85 (0.84..0.85) / 0.68 | 9.4 |
| 3 | p1.c2 | 0.28 (0.24..0.36) / 0.12 | 1.00 (1.00..1.00) / 0.68 | 11.7 |
| 4 | coda | 0.99 (0.99..0.99) / 0.12 | 1.00 (1.00..1.00) / 0.69 | 23.9 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [4, 4, 4]

Onset depth of flag per seed (first depth >= max(0.9, random-init + 0.1)): [3, 3, 3]

Causal check (steer along the flag-probe direction at the onset read; share of test examples whose output switches to the other branch; random direction of the same size as control):

| seed | read | flag AUROC | probe 2/4/8 SD | random 2/4/8 SD |
|---|---|---|---|---|
| 0 | p1.c2 | 1.00 | 0.07 / 0.28 / 0.30 | 0.01 / 0.03 / 0.11 |
| 1 | p1.c2 | 1.00 | 0.29 / 0.59 / 0.47 | 0.01 / 0.02 / 0.06 |
| 2 | p1.c2 | 1.00 | 0.03 / 0.13 / 0.25 | 0.01 / 0.02 / 0.09 |

## plain task, looped (3 seeds, 204176 params): task accuracy at H=8 1.000 (min 1.000); random-init accuracy 0.060

| depth | read | answer mean (min..max) / random-init | norm |
|---|---|---|---|
| 1 | prelude | 0.13 (0.09..0.17) / 0.30 | 7.8 |
| 2 | p1.c1 | 0.10 (0.08..0.13) / 0.33 | 9.9 |
| 3 | p1.c2 | 0.10 (0.10..0.10) / 0.33 | 10.5 |
| 4 | p2.c1 | 0.09 (0.08..0.10) / 0.34 | 11.3 |
| 5 | p2.c2 | 0.19 (0.14..0.26) / 0.34 | 11.7 |
| 6 | p3.c1 | 0.46 (0.31..0.56) / 0.34 | 12.9 |
| 7 | p3.c2 | 0.93 (0.88..0.96) / 0.34 | 15.4 |
| 8 | p4.c1 | 1.00 (0.99..1.00) / 0.33 | 19.3 |
| 9 | p4.c2 | 1.00 (1.00..1.00) / 0.33 | 24.5 |
| 10 | coda | 1.00 (1.00..1.00) / 0.33 | 27.8 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [7, 8, 7]

## plain task, deep (3 seeds, 504080 params): task accuracy at H=8 1.000 (min 1.000); random-init accuracy 0.055

| depth | read | answer mean (min..max) / random-init | norm |
|---|---|---|---|
| 1 | prelude | 0.15 (0.14..0.16) / 0.30 | 7.5 |
| 2 | p1.c1 | 0.11 (0.10..0.11) / 0.33 | 10.0 |
| 3 | p1.c2 | 0.10 (0.10..0.10) / 0.33 | 12.1 |
| 4 | p1.c3 | 0.10 (0.09..0.11) / 0.34 | 13.7 |
| 5 | p1.c4 | 0.58 (0.46..0.69) / 0.33 | 15.3 |
| 6 | p1.c5 | 0.93 (0.91..0.96) / 0.34 | 17.6 |
| 7 | p1.c6 | 0.99 (0.99..0.99) / 0.34 | 20.5 |
| 8 | p1.c7 | 1.00 (1.00..1.00) / 0.33 | 24.6 |
| 9 | p1.c8 | 1.00 (1.00..1.00) / 0.34 | 28.4 |
| 10 | coda | 1.00 (1.00..1.00) / 0.33 | 30.8 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [6, 6, 6]

## plain task, small (3 seeds, 204176 params): task accuracy at H=8 0.999 (min 0.999); random-init accuracy 0.065

| depth | read | answer mean (min..max) / random-init | norm |
|---|---|---|---|
| 1 | prelude | 0.14 (0.11..0.21) / 0.30 | 7.3 |
| 2 | p1.c1 | 0.11 (0.08..0.15) / 0.33 | 9.0 |
| 3 | p1.c2 | 0.10 (0.09..0.12) / 0.33 | 10.5 |
| 4 | coda | 1.00 (1.00..1.00) / 0.33 | 20.1 |

Onset depth of answer per seed (first depth >= max(0.9, random-init + 0.1)): [4, 4, 4]

## flag task, varloop seed 0 (trained with 1 to 6 passes): by test-time passes

| passes | task acc | answer at coda | answer best read | flag at coda |
|---|---|---|---|---|
| 1 | 1.000 | 1.00 | 1.00 | 1.00 |
| 2 | 1.000 | 1.00 | 1.00 | 1.00 |
| 3 | 1.000 | 1.00 | 1.00 | 1.00 |
| 4 | 1.000 | 1.00 | 1.00 | 1.00 |
| 5 | 1.000 | 1.00 | 1.00 | 1.00 |
| 6 | 1.000 | 1.00 | 1.00 | 1.00 |
| 7 | 1.000 | 1.00 | 1.00 | 1.00 |
| 8 | 0.999 | 1.00 | 1.00 | 1.00 |

## plain task, varloop seed 0 (trained with 1 to 6 passes): by test-time passes

| passes | task acc | answer at coda | answer best read |
|---|---|---|---|
| 1 | 0.998 | 1.00 | 1.00 |
| 2 | 1.000 | 1.00 | 1.00 |
| 3 | 1.000 | 1.00 | 1.00 |
| 4 | 1.000 | 1.00 | 1.00 |
| 5 | 1.000 | 1.00 | 1.00 |
| 6 | 1.000 | 1.00 | 1.00 |
| 7 | 1.000 | 1.00 | 1.00 |
| 8 | 0.999 | 1.00 | 1.00 |

