# RAG Project using FastAPI
 Overview

This project implements a Retrieval-Augmented Generation (RAG) system using FastAPI.
It fetches documents from Google Drive, processes them, creates embeddings, stores them in a vector database, and answers user queries based on those documents.

Features

* Google Drive integration
* Document processing & chunking
* Embeddings generation
* Vector search (FAISS)
* FastAPI backend
* Query answering using retrieved context

Tech Stack

* Python
* FastAPI
* FAISS
* OpenAI / Embeddings
* Google Drive API

  
Setup Instructions

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/rag-project-fastapi.git
cd rag-project-fastapi


2. Install dependencies

3. Add environment variables

Create a `.env` file:

OPENAI_API_KEY=your_api_key_here


4. Run the server

uvicorn api.main:app --reload


5. Open Swagger UI

http://127.0.0.1:8000/docs



 API Endpoints

 1. Sync Drive

POST /sync-drive

Fetches and processes documents from Google Drive.

Response

{
  "status": "synced"
}


 2. Ask Question

POST /ask

#### Request

```
{
  "query": "leave policy"
}
```

#### Response

```
{
  "answer": "Employees are entitled to 12 paid leaves per year...",
  "sources": ["gdrive"]
}
```

---

Project Structure

```
api/
connectors/
embedding/
processing/
search/
llm/
data/
```

Sample Output

* Retrieves relevant document chunks
* Generates answer based on context


