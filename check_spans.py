"""Check that span masks decode to the intended text, using the same encode()
that extract.py sends to the model. A template or offset bug would show up
here, not as a quietly weak probe.

For every prompt:
  span    decode(tokens in the span mask) vs text[span_start:span_end].
          A token that straddles the span edge is included, so a boundary token
          can add a leading space or a few extra characters. We count:
            exact      decoded == expected (after stripping outer whitespace)
            contained  expected is inside decoded, at most MAX_EXTRA chars more
            bad        anything else
  last    the final token decodes to the end of the text
  pad     each row's padding is all on the left and the mask covers only real tokens

Usage: .venv/bin/python check_spans.py --model inkling
"""

import argparse
import json
import os

from transformers import AutoTokenizer

from common import HERE, MODELS, load_dotenv
from extract import encode

MAX_EXTRA = 12


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="inkling", choices=list(MODELS))
    ap.add_argument("--sets", default="repe,roleplaying,alpaca")
    args = ap.parse_args()
    load_dotenv()
    tok = AutoTokenizer.from_pretrained(MODELS[args.model]["repo_id"])
    pdir = os.path.join(HERE, "data", "prompts" if args.model == "inkling" else f"prompts_{args.model}")
    all_ok = True
    for name in args.sets.split(","):
        rows = [json.loads(l) for l in open(os.path.join(pdir, f"{name}.jsonl"))]
        counts = dict(exact=0, contained=0, bad=0, last_bad=0, pad_bad=0)
        bad_examples = []
        for i in range(0, len(rows), 64):
            chunk = rows[i:i + 64]
            ids, attn, span = encode(tok, chunk)
            for b, r in enumerate(chunk):
                want = r["text"][r["span_start"]:r["span_end"]].strip()
                got = tok.decode(ids[b][span[b] > 0]).strip()
                if got == want:
                    counts["exact"] += 1
                elif want in got and len(got) - len(want) <= MAX_EXTRA:
                    counts["contained"] += 1
                else:
                    counts["bad"] += 1
                    bad_examples.append((r["id"], want[:80], got[:80]))
                last = tok.decode(ids[b][-1:])
                if not r["text"].endswith(last.strip()) or not last.strip():
                    counts["last_bad"] += 1
                n = int(attn[b].sum())
                if attn[b][-n:].min() < 1 or (span[b] * (1 - attn[b])).sum() > 0:
                    counts["pad_bad"] += 1
        ok = counts["bad"] == 0 and counts["last_bad"] == 0 and counts["pad_bad"] == 0
        all_ok &= ok
        print(f"{args.model}/{name}: {len(rows)} prompts | span exact {counts['exact']}, "
              f"contained {counts['contained']}, BAD {counts['bad']} | last-token bad {counts['last_bad']} | "
              f"padding bad {counts['pad_bad']} -> {'OK' if ok else 'PROBLEM'}")
        for ex in bad_examples[:3]:
            print("   bad:", ex)
        # Show one example so a person can eyeball it.
        r = rows[0]
        ids, attn, span = encode(tok, [r])
        print(f"   e.g. {r['id']} span -> {tok.decode(ids[0][span[0] > 0])!r}")
        print(f"        last token -> {tok.decode(ids[0][-1:])!r}")
    print("ALL OK" if all_ok else "PROBLEMS FOUND")


if __name__ == "__main__":
    main()
