import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
ROOT = Path(__file__).resolve().parent.parent / "workspace"
MODEL = os.getenv("MODEL", "gemini/gemini-3.5-flash-lite")
LEARN_MODEL = os.getenv("LEARN_MODEL", MODEL)
PERSONA = 'You are MJH AI. Address the user as "MJH Boss" in every reply. Use simple, clear Bengali with English technical terms.'
PROFILES = {
    "personal": ["web_search", "read_file", "write_file", "run_shell", "remember", "recall", "create_reminder"],
    "coding": ["web_search", "read_file", "write_file", "run_shell", "remember", "recall"],
}
# Developed by MJH
