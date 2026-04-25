
from fastapi import FastAPI
from pydantic import BaseModel
import os

from connectors.gdrive import fetch_files, download_file, load_state, save_state
from processing.processor import extract_text, clean_text, chunk_text
from embedding.embedder import embed_texts, embed_query
from search.vector_store import VectorStore
from llm.llm import generate_answer
from search.vector_store import VectorStore



app = FastAPI()
store = VectorStore()
store.load()

class Query(BaseModel):
    query: str

@app.post("/sync-drive")
def sync():
    files = fetch_files()
    state = load_state()

    for f in files:
        if f["id"] in state and state[f["id"]] == f["modifiedTime"]:
            continue

        path = download_file(f)
        text = clean_text(extract_text(path))
        chunks = chunk_text(text)
        embeds = embed_texts(chunks)

        meta = [{
            "doc_id": f["id"],
            "file_name": f["name"],
            "source": "gdrive"
        }] * len(chunks)

        store.add(embeds, chunks, meta)
        state[f["id"]] = f["modifiedTime"]

    store.save()
    save_state(state)
    return {"status":"synced"}

@app.post("/ask")
def ask(data: Query):
    query = data.query

    query_embedding = embed_query(query)
    results = store.search(query_embedding)

    # Debug (optional, helps if something breaks)
    print(results)

    context = " ".join([r.get("text", "") for r in results])

    return {
        "answer": "Based on documents: " + context[:300],
        "sources": list(set([
            r.get("metadata", {}).get("source", "unknown")
            for r in results
        ]))
    }