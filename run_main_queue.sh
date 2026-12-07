#!/bin/zsh
# Runs the workstream-2 configurations one at a time (memory), primary first.
cd /Users/laxyakumar/looped-probes
export OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OPENBLAS_NUM_THREADS=3 MKL_NUM_THREADS=3

for cfg in "inkling span_mean matched" "qwen span_mean matched" "inkling last matched" "qwen last matched" "inkling first48 matched" "qwen first48 matched" "inkling span_mean full" "qwen span_mean full"; do
  set -- ${=cfg}
  [ -f results/main/raw/$1_$2_$3.npz ] && continue
  .venv/bin/python main_mixture.py --model $1 --feature $2 --subset $3 > results/main_$1_$2_$3.log 2>&1
  if [ -f results/main/raw/inkling_$2_$3.npz ] && [ -f results/main/raw/qwen_$2_$3.npz ]; then
    .venv/bin/python main_table.py --feature $2 --subset $3 > results/main_table_$2_$3.log 2>&1
  fi
done
echo QUEUE_DONE
