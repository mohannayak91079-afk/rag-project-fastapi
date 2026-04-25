
# FINAL RAG PROJECT (FULLY MATCHES ASSIGNMENT)

## Features
- Google Drive (PDF, Docs, TXT)
- Incremental sync
- Chunking + metadata
- Embeddings (SentenceTransformers)
- FAISS storage (persistent)
- LLM answer generation
- FastAPI endpoints

## Run
1. Add service_account.json
2. export OPENAI_API_KEY=your_key
3. pip install -r requirements.txt
4. uvicorn api.main:app --reload

## APIs
POST /sync-drive
POST /ask

## Output
{
 "answer": "...",
 "sources": [...]
}
