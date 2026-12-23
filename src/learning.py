import json
from config.settings import LEARN_MODEL
from src import engine, memory

def distill(history, profile="personal"):
    if not history:
        return ""
    prompt = "List only lasting facts and preferences the user stated, as short bullets. No secrets or API keys. If none, reply NONE."
    text = engine.complete([{"role": "system", "content": prompt},
                            {"role": "user", "content": json.dumps(history[-30:], ensure_ascii=False)}], model=LEARN_MODEL).content or ""
    if text.strip() and text.strip() != "NONE":
        memory.save(profile, text, "learned")
    return text
# Developed by MJH
