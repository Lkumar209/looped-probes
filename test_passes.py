"""Read loop layer 12 on passes 1, 2, 3 for one prompt and check they differ."""

import torch
from common import setup, layers

PROMPT = "The capital of France is"
LAYER = 12

model = setup()
print("padding side:", model.tokenizer.padding_side)

with model.trace(PROMPT, remote=True) as tracer:
    outs = list().save()
    for step in tracer.iter[:3]:
        outs.append(layers(model)[LAYER].output)

print("visits captured:", len(outs))
hs = []
for i, o in enumerate(outs):
    t = o[0] if isinstance(o, (tuple, list)) else o
    print(f"pass {i + 1}: type={type(o).__name__} shape={tuple(t.shape)} dtype={t.dtype}")
    hs.append(t.float())

last = [h[0, -1] for h in hs]
for i in range(len(last)):
    for j in range(i + 1, len(last)):
        a, b = last[i], last[j]
        cos = torch.nn.functional.cosine_similarity(a, b, dim=0).item()
        rel = ((a - b).norm() / a.norm()).item()
        print(f"last token, pass {i + 1} vs {j + 1}: cosine={cos:.4f} rel_diff={rel:.4f} identical={torch.equal(a, b)}")
print("norms by pass:", [round(x.norm().item(), 2) for x in last])
