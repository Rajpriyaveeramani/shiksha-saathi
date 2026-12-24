import os
import fitz
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-m3")
client = chromadb.PersistentClient(path="chroma_db")
col = client.get_or_create_collection("campus", metadata={"hnsw:space": "cosine"})

def chunk(text, size=800, overlap=100):
    return [text[i:i + size] for i in range(0, len(text), size - overlap)]

def ingest_pdf(path, doc_name):
    doc = fitz.open(path)
    chunks, metas = [], []
    for page_no, page in enumerate(doc, 1):
        for c in chunk(page.get_text()):
            if c.strip():
                chunks.append(c)
                metas.append({"doc": doc_name, "page": page_no})
    if not chunks:
        return 0
    ids = [f"{doc_name}-{i}" for i in range(len(chunks))]
    col.upsert(ids=ids, documents=chunks, metadatas=metas,
               embeddings=model.encode(chunks).tolist())
    return len(chunks)

if __name__ == "__main__":
    folder = "../data/sample_docs"
    for name in os.listdir(folder):
        if name.lower().endswith(".pdf"):
            n = ingest_pdf(os.path.join(folder, name), name)
            print(name, "->", n, "chunks")