import os, tempfile, time, uuid
from config.settings import ROOT

def save(profile, text, kind="note"):
    folder = ROOT / profile / "notes"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{kind}-{uuid.uuid4().hex[:8]}.md"
    fd, tmp = tempfile.mkstemp(dir=folder)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(f"---\nkind: {kind}\ncreated: {time.strftime('%Y-%m-%dT%H:%M:%S')}\n---\n{text}\n")
    os.replace(tmp, path)  # atomic
    return f"Saved {path.name}"

def search(profile, query=""):
    words = query.lower().split()
    files = sorted((ROOT / profile / "notes").glob("*.md"), key=os.path.getmtime, reverse=True)
    notes = [f.read_text(encoding="utf-8") for f in files]
    return "\n".join([n for n in notes if not words or any(w in n.lower() for w in words)][:8])
# Developed by MJH
