import os, secrets
from typing import Literal
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from config.settings import PERSONA
from src import agent, learning

TOKEN = os.getenv("SERVER_TOKEN")
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Chat(BaseModel):
    message: str = ""
    image: str | None = None
    system: str = PERSONA
    history: list[dict] = []
    profile: Literal["personal", "coding"] = "personal"

def guard(token):
    if not secrets.compare_digest(token.encode(), TOKEN.encode()):
        raise HTTPException(401, "Wrong server token")

@app.post("/chat")
def chat(c: Chat, x_token: str = Header("")):
    guard(x_token)
    try:
        return {"reply": agent.run(c.message, c.history, c.profile, c.image, c.system)}
    except Exception as e:
        raise HTTPException(502, str(e)[:300])

@app.post("/learn")
def learn(c: Chat, x_token: str = Header("")):
    guard(x_token)
    return {"learned": learning.distill(c.history, c.profile)}

if __name__ == "__main__":
    import uvicorn
    if not TOKEN:
        raise SystemExit("Set SERVER_TOKEN in .env first")
    uvicorn.run(app, host=os.getenv("HOST", "127.0.0.1"), port=8000)
# Developed by MJH
