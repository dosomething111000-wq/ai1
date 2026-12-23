# MJH AI

## APK বানানো
1. ZIP extract করে ভেতরের সব file (`.github` folder সহ) GitHub repo-র root-এ push করুন।
2. Actions tab → Build APK → শেষ হলে `MJH-AI-debug` artifact download করুন।
3. App খুলে Settings → Gemini API key দিন → + Add New API Key।

## PWA
`cd app/src/main/assets && python -m http.server 8080`, তারপর Chrome-এ `http://localhost:8080`। অন্য device থেকে install করতে HTTPS hosting লাগবে।

## Agent server (optional)
`.env`-এ `SERVER_TOKEN` (নিজের বানানো লম্বা password) দিন, app Settings-এও একই token দিন। CLI: `python run.py personal` বা `coding`। Ollama: `MODEL=ollama_chat/llama3.2`। File লেখা ও shell শুধু CLI-তে, আপনার অনুমতি নিয়ে চলে। Python 3.10+।
`pip install -r requirements.txt`, `.env.example` কপি করে `.env` বানান, `python server.py`।
ফোন থেকে connect করতে `HOST=0.0.0.0` দিন এবং app-এ PC-র LAN IP দিন। Connection HTTP, তাই শুধু বিশ্বস্ত network-এ চালান।

<!-- Developed by MJH -->
