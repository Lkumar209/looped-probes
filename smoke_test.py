"""NDIF smoke test for Inkling 2 Mini (handoff step 2).

Goal: prove remote access works before writing any probe code.
  1. Load the model wrapper (meta weights only, nothing big downloads).
  2. Dump the module tree to module_tree.txt so we can find the real
     names of the looped layers and read sites (don't guess them).
  3. Run one remote trace and print the top-5 next tokens.

The API calls below come from the handoff notes, not from the nnsight blog
code itself (couldn't find the post online). If an import or call fails,
copy the blog's code here instead and note what changed.

Run:
  export NDIF_API_KEY=...   # in your shell, never in this file
  python smoke_test.py
"""

import os
import sys
import time

MODEL_ID = os.environ.get("MODEL_ID", "thinkingmachines/inkling-2-mini")
PROMPT = "The capital of France is"


def load_model():
    try:
        from nnsight import TransformersModel  # name per handoff
    except ImportError:
        try:
            from nnsight.modeling.transformers import TransformersModel
        except ImportError as e:
            sys.exit(f"Could not import TransformersModel from nnsight: {e}\n"
                     "Check the nnsight blog post for the exact import.")
    return TransformersModel(MODEL_ID, task="image-text-to-text")


def load_dotenv(path=".env"):
    """Read KEY=VALUE lines from .env into os.environ (never printed)."""
    if not os.path.exists(path):
        return
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def main():
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))
    key = os.environ.get("NDIF_API_KEY")
    if not key:
        sys.exit("NDIF_API_KEY is not set. Put NDIF_API_KEY=... in .env or export it.")

    import nnsight
    from nnsight import CONFIG
    print("nnsight", nnsight.__version__)
    CONFIG.set_default_api_key(key)

    model = load_model()
    with open("module_tree.txt", "w") as f:
        f.write(str(model))
    print("Wrote module_tree.txt")

    t0 = time.time()
    with model.trace(PROMPT, remote=True):
        logits = model.output.logits.save()
    print(f"Remote trace took {time.time() - t0:.1f}s")

    last = logits[0, -1]
    top = last.topk(5)
    tok = model.tokenizer
    for score, idx in zip(top.values.tolist(), top.indices.tolist()):
        print(f"{tok.decode([idx])!r:>15}  {score:.2f}")


if __name__ == "__main__":
    main()
