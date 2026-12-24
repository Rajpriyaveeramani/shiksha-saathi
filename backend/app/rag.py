import os
from dotenv import load_dotenv
from google import genai
from .ingest import col, model
from .lang import detect_lang

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
THRESHOLD = 0.45

PROMPT = """You are Shiksha Saathi, a friendly campus helper.
Answer ONLY using the context below. Keep it short and simple.
The student wrote in: {lang}. Reply in the same language and style.
If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}"""

def answer(question: str):
    lang = detect_lang(question)
    q_emb = model.encode([question]).tolist()
    res = col.query(query_embeddings=q_emb, n_results=4)
    if not res["documents"][0]:
        return None, 0.0, [], lang
    confidence = max(1 - d for d in res["distances"][0])
    if confidence < THRESHOLD:
        return None, confidence, [], lang
    context = "\n---\n".join(res["documents"][0])
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=PROMPT.format(lang=lang, context=context, question=question))
    sources = [f'{m["doc"]} (p.{m["page"]})' for m in res["metadatas"][0]]
    return resp.text, confidence, sources, lang