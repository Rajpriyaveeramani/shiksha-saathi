# Shiksha Saathi

Multilingual RAG-based campus chatbot (Smart India Hackathon 2025, PS ID: SIH25104, Language Agnostic Chatbot).

Students ask questions in English, Hindi, Tamil, Telugu, Malayalam, or code-mixed text (Tanglish, Hinglish) and get answers grounded in official college documents, with the source shown.

## Features
- RAG pipeline over college PDFs (fees, scholarships, academic calendar)
- Multilingual embeddings (BAAI/bge-m3), so no translation step is needed for retrieval
- Language detection, including Tanglish and Hinglish
- Confidence score with human handoff for unanswered questions
- Source citation with every answer
- Simple web chat interface

## Tech Stack
| Layer | Technology |
|---|---|
| Backend | Python 3.12, FastAPI |
| Vector DB | ChromaDB |
| Embeddings | BAAI/bge-m3 |
| LLM | Google Gemini (gemini-3.5-flash-lite) |
| PDF parsing | PyMuPDF |
| Frontend | HTML, CSS, JavaScript |

## How it works
1. PDFs are split into chunks and stored in ChromaDB with embeddings.
2. A question is embedded and the top matching chunks are retrieved.
3. If confidence is below the threshold, the question is handed off to staff.
4. Otherwise Gemini answers using only the retrieved context, in the student's language.

## Setup
```bash
git clone https://github.com/Rajpriyaveeramani/shiksha-saathi.git
cd shiksha-saathi/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Create `backend/.env`:

## Evaluation
20 test questions (English, Tanglish, Hinglish, Hindi, Tamil).
| Metric | Result |
|---|---|
| Answer accuracy | 94% (17/18) |
| Correct handoff on out-of-scope questions | 100% (2/2) |
| Language detection | 95% (19/20) |
| Average latency | 3.0 s |