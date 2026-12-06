"""Save per-prompt activations at all 36 loop visits (12 loop layers x 3 passes).

For each prompt and visit we save two vectors, computed on the NDIF server so
only 2 x 36 vectors per prompt come back:
  span_mean  mean over the probe span (Apollo-style: assistant text minus its
             last 5 words; built by build_datasets.py)
  last       the final token of the prompt

We tokenize and left-pad ourselves and pass input_ids + attention_mask, so the
span positions computed here are exactly the positions the model sees.
Prompts are sorted by length before batching to cut padding.

Input: a prompts JSONL from build_datasets.py. Output: one .pt shard per batch:
  span_mean, last   float16 (batch, 12 layers, 3 passes, 2304)
  ids, groups, labels, splits, dataset, layers, passes, model_id

Usage:
  .venv/bin/python extract.py data/prompts/repe.jsonl activations/repe --batch-size 32 --workers 2
Reruns skip shards that already exist.
"""

import argparse
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import torch
from common import setup, layers, MODELS


def read_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def encode(tok, rows, first_n=None):
    """Left-padded input_ids, attention_mask and a 0/1 span mask over tokens.
    With first_n, the span mask keeps only the first first_n span tokens of each row."""
    encs = [tok(r["text"], add_special_tokens=False, return_offsets_mapping=True) for r in rows]
    T = max(len(e["input_ids"]) for e in encs)
    pad = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id  # Llama has no pad token
    ids = torch.full((len(rows), T), pad, dtype=torch.long)
    attn = torch.zeros((len(rows), T), dtype=torch.long)
    span = torch.zeros((len(rows), T), dtype=torch.float32)
    for b, (r, e) in enumerate(zip(rows, encs)):
        n = len(e["input_ids"])
        off = T - n
        ids[b, off:] = torch.tensor(e["input_ids"])
        attn[b, off:] = 1
        for t, (cs, ce) in enumerate(e["offset_mapping"]):
            if ce > r["span_start"] and cs < r["span_end"]:  # token overlaps the span
                span[b, off + t] = 1.0
        if span[b].sum() == 0:
            raise ValueError(f"empty token span for {r['id']}")
        if first_n is not None:
            pos = span[b].nonzero().squeeze(1)
            if len(pos) < first_n:
                raise ValueError(f"{r['id']} has {len(pos)} span tokens, fewer than --first-n {first_n}")
            span[b, pos[first_n:]] = 0.0
    return ids, attn, span


def extract_batch(model, rows, name, first_n=None):
    cfg = MODELS[name]
    LOOP_LAYERS, N_PASSES = cfg["read_layers"], cfg["n_passes"]
    ids, attn, span = encode(model.tokenizer, rows, first_n)
    with model.trace({"input_ids": ids, "attention_mask": attn}, remote=True) as tracer:
        reads = list().save()
        for step in tracer.iter[:N_PASSES]:
            for L in LOOP_LAYERS:  # execution order within a pass
                o = layers(model, name)[L].output
                h = o[0] if isinstance(o, (tuple, list)) else o       # (B, T, D), bf16
                m = span.to(h.device)                                 # (B, T)
                # (B,1,T) @ (B,T,D) -> span sum in fp32; the fp32 copy is tens of MB, transient
                mean = torch.bmm(m.unsqueeze(1), h.float()).squeeze(1) / m.sum(1, keepdim=True)
                reads.append(torch.stack([mean, h[:, -1].float()]).half())  # (2, B, D)
        # Stop after the last read: the rest of the model (later layers and the
        # 200k-vocab logits, which caused out-of-memory errors) is never needed.
        tracer.stop()
    want = N_PASSES * len(LOOP_LAYERS)
    if len(reads) != want:
        raise RuntimeError(f"expected {want} reads, got {len(reads)}")
    x = torch.stack([r.float() for r in reads])                       # (P*L, 2, B, D)
    x = x.view(N_PASSES, len(LOOP_LAYERS), 2, len(rows), -1)          # (P, L, 2, B, D)
    x = x.permute(2, 3, 1, 0, 4).contiguous()                         # (2, B, L, P, D)
    return x[0], x[1], int(attn.sum(1).max())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompts")
    ap.add_argument("--model", default="inkling", choices=list(MODELS))
    ap.add_argument("out_dir")
    ap.add_argument("--batch-size", type=int, default=32)
    ap.add_argument("--max-tokens", type=int, default=4096, help="padded tokens per batch")
    ap.add_argument("--first-n", type=int, default=None,
                    help="span_mean over only the first N span tokens (rows with fewer are an error)")
    ap.add_argument("--workers", type=int, default=1, help="traces in flight at once")
    ap.add_argument("--limit", type=int, default=None, help="only the first N prompts (for testing)")
    args = ap.parse_args()

    rows = read_jsonl(args.prompts)
    tok_len = lambda r: len(r["text"])
    rows.sort(key=tok_len)
    if args.limit:
        rows = rows[: args.limit]
    os.makedirs(args.out_dir, exist_ok=True)
    model = setup(args.model)
    cfg = MODELS[args.model]

    # Batches: at most --batch-size prompts and at most --max-tokens padded tokens.
    tok = model.tokenizer
    lens = [len(tok(r["text"], add_special_tokens=False)["input_ids"]) for r in rows]
    batches, cur, width = [], [], 0
    for r, n in zip(rows, lens):
        w = max(width, n)  # padded width if r joins this batch
        if cur and (len(cur) >= args.batch_size or (len(cur) + 1) * w > args.max_tokens):
            batches.append(cur)
            cur, w = [], n
        cur.append(r)
        width = w
    if cur:
        batches.append(cur)

    jobs = []
    for b, chunk in enumerate(batches):
        path = os.path.join(args.out_dir, f"shard_{b:04d}.pt")
        if os.path.exists(path):
            print(f"skip {path} (exists)", flush=True)
        else:
            jobs.append((path, chunk))
    print(f"{len(rows)} prompts, {len(jobs)} batches to run, {args.workers} at a time", flush=True)

    def run(path, chunk):
        t0 = time.time()
        span_mean, last, T = extract_batch(model, chunk, args.model, args.first_n)
        torch.save({
            "span_mean": span_mean.half(), "last": last.half(),
            "ids": [r["id"] for r in chunk], "groups": [r["group"] for r in chunk],
            "labels": [r["label"] for r in chunk], "splits": [r["split"] for r in chunk],
            "dataset": chunk[0]["dataset"], "layers": cfg["read_layers"],
            "passes": list(range(1, cfg["n_passes"] + 1)), "model_id": cfg["repo_id"],
            "first_n": args.first_n,
        }, path)
        return f"saved {path}: {len(chunk)} prompts, max {T} tokens, {time.time() - t0:.0f}s"

    t_all = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(run, p, c): p for p, c in jobs}
        for f in as_completed(futs):
            try:
                print(f.result(), flush=True)
            except Exception as e:
                print(f"FAILED {futs[f]}: {type(e).__name__}: {e}", flush=True)
    print(f"done in {(time.time() - t_all) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
