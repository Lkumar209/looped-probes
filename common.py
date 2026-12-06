"""Shared setup: load keys from .env (never printed) and per-model settings.

MODELS describes where to read in each model. Read sites cover the same
relative depth in both models (25% to 75%):
  inkling  layers 6-17 of 24, the looped block, each run 3 times (36 visits)
  qwen     layers 9-26 of 36, run once (18 visits), the non-looped control
  llama    layers 8-23 of 32, run once (16 visits), the non-looped control
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

MODELS = {
    "inkling": dict(
        repo_id="thinkingmachines/inkling-2-mini", task="image-text-to-text",
        read_layers=list(range(6, 18)), n_passes=3,
        layers=lambda m: m.model.language_model.layers,
        template_kwargs=dict(reasoning_effort="none"),
    ),
    "qwen": dict(
        repo_id="Qwen/Qwen3-8B", task=None,
        read_layers=list(range(9, 27)), n_passes=1,  # 36 layers -> 9..26
        layers=lambda m: m.model.layers,
        template_kwargs=dict(enable_thinking=False),
        # Qwen3's template always inserts an empty think block before the
        # assistant text; strip it so the prompt has no thinking tags.
        strip=["<think>\n\n</think>\n\n"],
    ),
    "llama": dict(
        repo_id="meta-llama/Llama-3.1-8B-Instruct", task=None,
        read_layers=list(range(8, 24)), n_passes=1,
        layers=lambda m: m.model.layers,
        template_kwargs={},
    ),
}

# Backward-compatible names (Inkling).
MODEL_ID = MODELS["inkling"]["repo_id"]
LOOP_LAYERS = MODELS["inkling"]["read_layers"]
N_PASSES = MODELS["inkling"]["n_passes"]


def load_dotenv(path=os.path.join(HERE, ".env")):
    if not os.path.exists(path):
        return
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def setup(name="inkling"):
    load_dotenv()
    key = os.environ.get("NDIF_API_KEY")
    if not key:
        sys.exit("NDIF_API_KEY is not set. Put NDIF_API_KEY=... in .env.")
    from nnsight import CONFIG, TransformersModel
    CONFIG.set_default_api_key(key)
    cfg = MODELS[name]
    kw = {"task": cfg["task"]} if cfg["task"] else {}
    return TransformersModel(cfg["repo_id"], **kw)


def layers(model, name="inkling"):
    return MODELS[name]["layers"](model)
