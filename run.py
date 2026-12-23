import sys
from config.settings import PROFILES
from src import agent, learning, memory

profile = sys.argv[1] if len(sys.argv) > 1 else "personal"
if profile not in PROFILES:
    raise SystemExit("Profile: personal or coding")

def confirm(name, args):
    return input(f"Allow {name} {args!r}? [y/N] ").lower() == "y"

history = []
print("MJH AI ready, MJH Boss. 'exit' to quit.\n" + memory.search(profile, "reminder"))
try:
    while (q := input("> ").strip()) != "exit":
        try:
            a = agent.run(q, history, profile, confirm=confirm)
        except Exception as e:
            print("Error:", e)
            continue
        print(a)
        history += [{"role": "user", "text": q}, {"role": "model", "text": a}]
except (KeyboardInterrupt, EOFError):
    pass
learning.distill(history, profile)
# Developed by MJH
