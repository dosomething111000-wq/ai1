import json, time
import litellm
from config.settings import ROOT, MODEL

def complete(messages, model=MODEL, tools=None):
    r = litellm.completion(model=model, messages=messages, tools=tools, num_retries=2)
    try:
        cost = litellm.completion_cost(r)
    except Exception:
        cost = None  # price unknown for this model
    log("usage", {"model": model, "tokens": r.usage.total_tokens, "cost_usd": cost})
    return r.choices[0].message

def log(name, data):
    ROOT.mkdir(exist_ok=True)
    with open(ROOT / f"{name}.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"time": time.time(), **data}, ensure_ascii=False) + "\n")
# Developed by MJH
