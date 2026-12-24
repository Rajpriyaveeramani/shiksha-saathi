from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .rag import answer

app = FastAPI(title="Shiksha Saathi")
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

class Ask(BaseModel):
    question: str

@app.post("/chat")
def chat(body: Ask):
    text, conf, sources, lang = answer(body.question)
    if text is None:
        return {"answer": "Sorry, I'm not sure. I have sent your question to the office staff.",
                "confidence": conf, "handoff": True, "language": lang}
    return {"answer": text, "confidence": conf, "sources": sources,
            "handoff": False, "language": lang}