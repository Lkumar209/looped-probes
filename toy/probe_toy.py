"""Probing as reconstruction on the toy models (workstream 4, step 3 and 4).

For every trained model in toy/runs/ and every read (query-token residual after the prelude,
after each core block application, after the coda), fit linear probes (multinomial logistic
regression, 2000 train / 1000 test examples, fixed eval seed) for:
  query    the query node (input)
  hop_h    the node h hops down the target chain, h = 1..H
  answer   the model's training target
  flag     (flag task) whether an intermediate node is flagged; AUROC
  unrelated  parity of the number of edge tokens (input-determined, not needed for the task)
Controls: the same probes on a randomly initialized copy of each model (same arch, untrained),
and a shuffled-label probe for the answer at every read. Also the mean L2 norm of the read.
Eval: H = MAX_HOPS (8) for the plain task, H = 6 for the flag task (16 nodes, 2 flagged: flag about 50/50).
The varloop model is read at 1..8 passes.

Causal check (flag task): add a multiple of the flag-probe direction at one read and measure
how often the output switches between the two possible answers; same with a random direction.

Usage: python toy/probe_toy.py            (all runs)
Output: toy/results/probe_{task}_{arch}_s{seed}.json
"""

import glob
import json
import os
import sys

import numpy as np
import torch
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loop_toy  # noqa: E402
from loop_toy import HERE, build, make_batch, set_size  # noqa: E402

N_TR, N_TE = 2000, 1000


def probe_acc(Xtr, ytr, Xte, yte, binary=False):
    if len(np.unique(ytr)) < 2:
        return float("nan")
    clf = LogisticRegression(C=1.0, max_iter=2000).fit(Xtr, ytr)
    if binary:
        return float(roc_auc_score(yte, clf.decision_function(Xte))) if len(np.unique(yte)) == 2 else float("nan")
    return float((clf.predict(Xte) == yte).mean())


def reads(model, bt, passes=None):
    with torch.no_grad():
        logits, rec = model(bt, passes, record=True)
    return logits, [(n, h.numpy()) for n, h in rec]


def targets(bt, task, H):
    t = {"query": bt["q"].numpy(), "answer": bt["y"].numpy(),
         "unrelated": (bt["mask"].sum(1).numpy() % 2)}
    for h in range(1, H + 1):
        t[f"hop_{h}"] = bt["chain"][:, h].numpy()
    if task == "flag":
        t["flag"] = bt["flag"].numpy()
    return t


def probe_all(model, bt, task, H, passes=None, rng=None):
    logits, R = reads(model, bt, passes)
    T = targets(bt, task, H)
    out = []
    for name, X in R:
        X = (X - X[:N_TR].mean(0)) / (X[:N_TR].std(0) + 1e-6)
        row = dict(read=name, norm=float(np.linalg.norm(R[[n for n, _ in R].index(name)][1], axis=1).mean()))
        for k, y in T.items():
            row[k] = probe_acc(X[:N_TR], y[:N_TR], X[N_TR:], y[N_TR:], binary=(k in ("flag", "unrelated")))
        ys = rng.permutation(T["answer"][:N_TR])
        row["answer_shuffled"] = probe_acc(X[:N_TR], ys, X[N_TR:], T["answer"][N_TR:])
        out.append(row)
    acc = float((logits.argmax(-1) == bt["y"]).float().mean())
    return out, acc


def causal_flag(model, bt, H, read, rng, alphas=(2, 4, 8)):
    """Steer along the flag probe direction at `read`. Outcome: share of examples whose output
    moves to the other branch (hop H-1 node if flag=0, hop H node if flag=1)."""
    _, R = reads(model, bt)
    X = dict(R)[read]
    y = bt["flag"].numpy()
    mu, sd = X[:N_TR].mean(0), X[:N_TR].std(0) + 1e-6
    clf = LogisticRegression(C=1.0, max_iter=2000).fit((X[:N_TR] - mu) / sd, y[:N_TR])
    w = clf.coef_[0] / sd                                      # direction in raw residual space
    w = w / np.linalg.norm(w)
    proj_sd = float(((X[:N_TR] - mu) @ w).std())
    te = slice(N_TR, None)
    chain = bt["chain"].numpy()
    other = np.where(y == 1, chain[np.arange(len(y)), H], chain[np.arange(len(y)), H - 1])
    res = {}
    for kind in ["probe", "random"]:
        d = w if kind == "probe" else (lambda v: v / np.linalg.norm(v))(rng.standard_normal(len(w)))
        for a in alphas:
            sign = np.where(y == 1, -1.0, 1.0)                 # push toward the other flag value
            delta = torch.tensor((a * proj_sd) * sign[:, None] * d[None], dtype=torch.float32)

            def hook(name, h):
                if name == read:
                    h = h.clone(); h[:, 0] += delta
                return h
            with torch.no_grad():
                pred = model(bt, hook=hook).argmax(-1).numpy()
            res[f"{kind}_x{a}sd"] = dict(switched=float((pred[te] == other[te]).mean()),
                                         unchanged=float((pred[te] == bt["y"].numpy()[te]).mean()))
    return res


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    for path in sorted(glob.glob(os.path.join(HERE, "runs", "*.json"))):
        if "pilot" in path:
            continue
        cfg = json.load(open(path))
        set_size(cfg["N"], cfg.get("max_hops", 16))
        task, arch, seed = cfg["task"], cfg["arch"], cfg["seed"]
        out_path = os.path.join(HERE, "results", f"probe_{task}_{arch}_s{seed}.json")
        if os.path.exists(out_path) and os.path.getmtime(out_path) > os.path.getmtime(path):
            continue
        rng = np.random.default_rng(0)
        H = loop_toy.MAX_HOPS if task == "plain" else min(6, loop_toy.MAX_HOPS)
        bt = make_batch(N_TR + N_TE, H, np.random.default_rng(777), task)
        model = build(arch); model.load_state_dict(torch.load(path[:-5] + ".pt")); model.eval()
        torch.manual_seed(10_000 + seed)
        rand = build(arch); rand.eval()
        res = dict(task=task, arch=arch, seed=seed, H=H, n_params=cfg["n_params"])
        if arch == "varloop":
            res["by_passes"] = {}
            for p in range(1, 9):
                rows, acc = probe_all(model, bt, task, H, p, rng)
                res["by_passes"][p] = dict(rows=rows, acc=acc)
            rows_r, acc_r = probe_all(rand, bt, task, H, 4, rng)
        else:
            res["rows"], res["acc"] = probe_all(model, bt, task, H, None, rng)
            rows_r, acc_r = probe_all(rand, bt, task, H, None, rng)
        res["random_init"] = dict(rows=rows_r, acc=acc_r)
        if task == "flag" and arch != "varloop":
            # earliest read where the flag reaches AUROC >= 0.9, else the best read
            fl = [r["flag"] for r in res["rows"]]
            j = next((i for i, v in enumerate(fl) if v >= 0.9), int(np.nanargmax(fl)))
            res["causal"] = dict(read=res["rows"][j]["read"], flag_auroc=fl[j], effects=causal_flag(model, bt, H, res["rows"][j]["read"], rng))
        json.dump(res, open(out_path, "w"), indent=1)
        print("probed", os.path.basename(out_path), "acc", res.get("acc"), flush=True)


if __name__ == "__main__":
    torch.set_num_threads(1)
    main()
