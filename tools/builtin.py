import subprocess
from config.settings import ROOT
from src import memory

DANGEROUS = {"write_file", "run_shell"}

def safe_path(profile, path):
    base = (ROOT / profile / "files").resolve()
    base.mkdir(parents=True, exist_ok=True)
    full = (base / path).resolve()
    if not full.is_relative_to(base):
        raise ValueError("Path is outside the workspace")
    return full

def web_search(profile, query):
    from ddgs import DDGS
    return str(list(DDGS().text(query, max_results=5)))

def read_file(profile, path):
    return safe_path(profile, path).read_text(encoding="utf-8")[:20000]

def write_file(profile, path, content):
    p = safe_path(profile, path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"Wrote {path}"

def run_shell(profile, command):
    r = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60, cwd=safe_path(profile, "."))
    return f"exit {r.returncode}\n{(r.stdout + r.stderr)[-8000:]}"

def remember(profile, text):
    return memory.save(profile, text)

def recall(profile, query):
    return memory.search(profile, query) or "Nothing found"

def create_reminder(profile, text, when):
    return memory.save(profile, f"{when}: {text}", "reminder")

ARGS = {"web_search": ["query"], "read_file": ["path"], "write_file": ["path", "content"], "run_shell": ["command"],
        "remember": ["text"], "recall": ["query"], "create_reminder": ["text", "when"]}

def schemas(names):
    return [{"type": "function", "function": {"name": n, "description": n.replace("_", " "), "parameters": {
        "type": "object", "properties": {a: {"type": "string"} for a in ARGS[n]}, "required": ARGS[n]}}} for n in names]
# Developed by MJH
