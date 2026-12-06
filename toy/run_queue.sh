#!/bin/zsh
# Toy training queue, 2 jobs at a time (args: task arch seed). Skips finished runs.
cd /Users/laxyakumar/looped-probes
job() { [ -f toy/runs/$1_$2_s$3.json ] && return; steps=1500; [ $2 = varloop ] && steps=2500;
  .venv/bin/python toy/loop_toy.py train --task $1 --arch $2 --seed $3 --steps $steps --batch 256 --lr 2e-3 --threads 1 > toy/train_$1_$2_s$3.log 2>&1; }
typeset -fx job 2>/dev/null
cat toy/queue.txt | while read t a s; do echo "$t $a $s"; done | xargs -P 2 -L 1 zsh -c 'cd /Users/laxyakumar/looped-probes; t=$0; a=$1; s=$2; [ -f toy/runs/${t}_${a}_s${s}.json ] && exit 0; steps=1500; [ $a = varloop ] && steps=2500; .venv/bin/python toy/loop_toy.py train --task $t --arch $a --seed $s --steps $steps --batch 256 --lr 2e-3 --threads 1 > toy/train_${t}_${a}_s${s}.log 2>&1'
echo TOY_QUEUE_DONE
