"""Toy looped vs non-looped transformers on chain following (workstream 4).

Task and model design follow David Louapre, "Looped Transformers: Thinking twice with the same
weights" (Hugging Face, Nov 25 2026, https://dlouapre-looped-transformers.hf.space/, text CC-BY 4.0).
This is our own code written from the post's description (the post states no license for its
script), scaled down to run on a laptop CPU.

Task: N nodes. A random permutation gives the target chain perm[0] -> ... -> perm[H] (H hops) and
distractor chains (each other edge kept with prob 1 - P_BREAK). Input = one token per edge,
embedded as e_src(a) + e_dst(b), plus one query token e_q(perm[0]). No positions: the input is a
set. The model reads out at the query token.
  plain task: answer = perm[H] (last node of the query's chain)
  flag task:  a fixed set of FLAGGED nodes; flag = 1 if any intermediate node perm[1..H-1] is
              flagged. answer = perm[H] if flag == 0 else perm[H-1]. The output is a node id
              either way, so the flag is never shown in the output (a hidden variable).

Models (all: d=64, 4 heads, MLP 4d, pre-LN, 1 prelude + core + 1 coda block, plain carry:
the core is applied to the residual again, no gate, no re-injection):
  deep     core = 8 distinct blocks, 1 pass       (10 blocks applied, 10 stored)
  looped   core = 2 blocks, 4 passes              (10 applied, 4 stored)
  small    core = 2 blocks, 1 pass                (4 applied, 4 stored; equal params to looped)
  varloop  core = 2 blocks, passes ~ U{1..6} per training step, any number at test

Usage: python toy/loop_toy.py train --arch looped --seed 0 [--task flag]
Saves toy/runs/{task}_{arch}_s{seed}.pt and a json log.
"""

import argparse
import json
import math
import os
import time

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as Fn

HERE = os.path.dirname(os.path.abspath(__file__))
N = 32
D, HEADS = 64, 4
P_BREAK = 0.2
MAX_HOPS = 16
FLAGGED = list(range(4))          # node ids flagged (fixed, learned from data); reset by set_size()


def set_size(n, max_hops):
    """Change the graph size (module globals used by make_batch / LoopNet)."""
    global N, MAX_HOPS, FLAGGED
    N, MAX_HOPS = n, max_hops
    FLAGGED = list(range(max(1, n // 8)))
ARCHS = {"deep": (8, 1), "looped": (2, 4), "small": (2, 1), "varloop": (2, None)}


def make_batch(B, hops, gen, task="plain"):
    """hops: int or array (B,). Returns dict of tensors and per-example metadata."""
    hops = np.broadcast_to(np.asarray(hops), (B,))
    src = np.zeros((B, N - 1), np.int64); dst = np.zeros((B, N - 1), np.int64); mask = np.zeros((B, N - 1), bool)
    chain = np.full((B, MAX_HOPS + 1), -1, np.int64)
    for b in range(B):
        perm = gen.permutation(N)
        H = hops[b]
        chain[b, :H + 1] = perm[:H + 1]
        k = 0
        for j in range(N - 1):
            if j == H:           # target chain ends at perm[H]
                continue
            if j < H or gen.random() > P_BREAK:
                src[b, k], dst[b, k], mask[b, k] = perm[j], perm[j + 1], True
                k += 1
        # shuffle edge order (the model has no positions anyway)
        o = gen.permutation(k)
        src[b, :k], dst[b, :k] = src[b, :k][o], dst[b, :k][o]
    q = chain[:, 0]
    ans = chain[np.arange(B), hops]
    flag = np.array([np.isin(chain[b, 1:hops[b]], FLAGGED).any() for b in range(B)]).astype(np.int64)
    if task == "flag":
        ans = np.where(flag == 1, chain[np.arange(B), hops - 1], ans)
    t = lambda a: torch.from_numpy(np.ascontiguousarray(a))
    return dict(src=t(src), dst=t(dst), mask=t(mask), q=t(q), y=t(ans), flag=t(flag), chain=t(chain), hops=t(hops.copy()))


class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(D), nn.LayerNorm(D)
        self.attn = nn.MultiheadAttention(D, HEADS, batch_first=True)
        self.mlp = nn.Sequential(nn.Linear(D, 4 * D), nn.GELU(), nn.Linear(4 * D, D))

    def forward(self, h, pad):
        x = self.ln1(h)
        h = h + self.attn(x, x, x, key_padding_mask=pad, need_weights=False)[0]
        return h + self.mlp(self.ln2(h))


class LoopNet(nn.Module):
    def __init__(self, n_core, passes):
        super().__init__()
        self.e_src, self.e_dst, self.e_q = nn.Embedding(N, D), nn.Embedding(N, D), nn.Embedding(N, D)
        self.prelude, self.coda = Block(), Block()
        self.core = nn.ModuleList([Block() for _ in range(n_core)])
        self.passes = passes
        self.ln_f, self.head = nn.LayerNorm(D), nn.Linear(D, N)

    def forward(self, bt, passes=None, record=False, hook=None):
        """record=True returns the query-token residual after the prelude, after every core block
        application, and after the coda: list of (name, (B, D)). hook(name, h) may edit h."""
        passes = passes or self.passes
        e = self.e_src(bt["src"]) + self.e_dst(bt["dst"])
        h = torch.cat([self.e_q(bt["q"])[:, None], e], 1)
        pad = torch.cat([torch.zeros_like(bt["mask"][:, :1]), ~bt["mask"]], 1)
        rec = []

        def step(name, h):
            if hook is not None:
                h = hook(name, h)
            if record:
                rec.append((name, h[:, 0].detach().clone()))
            return h
        h = step("prelude", self.prelude(h, pad))
        for p in range(passes):
            for i, blk in enumerate(self.core):
                h = step(f"p{p + 1}.c{i + 1}", blk(h, pad))
        h = step("coda", self.coda(h, pad))
        logits = self.head(self.ln_f(h[:, 0]))
        return (logits, rec) if record else logits


def build(arch):
    n_core, passes = ARCHS[arch]
    return LoopNet(n_core, passes or 1)


def train(arch, seed, task, steps, batch, lr, out):
    torch.manual_seed(seed)
    gen = np.random.default_rng(seed)
    model = build(arch)
    nparam = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01, betas=(0.9, 0.98))
    warm = 200
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / warm) * 0.5 * (1 + math.cos(math.pi * min(1, s / steps))))
    log, t0 = [], time.time()
    for s in range(steps):
        maxh = int(min(MAX_HOPS, 4 + (MAX_HOPS - 4) * s / (0.4 * steps)))   # curriculum 4 -> MAX_HOPS over 40%
        hops = gen.integers(2 if task == "flag" else 1, maxh + 1, batch)
        bt = make_batch(batch, hops, gen, task)
        passes = int(gen.integers(1, 7)) if arch == "varloop" else None
        loss = Fn.cross_entropy(model(bt, passes), bt["y"])
        opt.zero_grad(); loss.backward()
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step(); sched.step()
        if s % 250 == 0 or s == steps - 1:
            log.append(dict(step=s, loss=float(loss.detach()), maxh=maxh, t=time.time() - t0))
            print(json.dumps(log[-1]), flush=True)
    # accuracy by hops
    model.eval()
    acc = {}
    eg = np.random.default_rng(10_000 + seed)
    with torch.no_grad():
        for H in range(2, MAX_HOPS + 1):
            bt = make_batch(500, H, eg, task)
            if arch == "varloop":
                acc[H] = {p: float((model(bt, p).argmax(-1) == bt["y"]).float().mean()) for p in range(1, 9)}
            else:
                acc[H] = float((model(bt).argmax(-1) == bt["y"]).float().mean())
    torch.save(model.state_dict(), out + ".pt")
    json.dump(dict(arch=arch, seed=seed, task=task, steps=steps, batch=batch, lr=lr, n_params=nparam, N=N, D=D, max_hops=MAX_HOPS,
                   flagged=FLAGGED, log=log, acc_by_hops=acc, train_seconds=time.time() - t0), open(out + ".json", "w"), indent=1)
    print("acc by hops", acc, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["train"])
    ap.add_argument("--arch", default="looped", choices=list(ARCHS))
    ap.add_argument("--task", default="plain", choices=["plain", "flag"])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--steps", type=int, default=4000)
    ap.add_argument("--batch", type=int, default=128)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--n-nodes", type=int, default=16)
    ap.add_argument("--max-hops", type=int, default=8)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    set_size(a.n_nodes, a.max_hops)
    os.makedirs(os.path.join(HERE, "runs"), exist_ok=True)
    train(a.arch, a.seed, a.task, a.steps, a.batch, a.lr, os.path.join(HERE, "runs", f"{a.task}_{a.arch}_s{a.seed}{a.tag}"))
