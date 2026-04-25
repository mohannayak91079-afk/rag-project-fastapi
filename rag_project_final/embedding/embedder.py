
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def embed_texts(texts):
    return model.encode(texts, batch_size=16, show_progress_bar=False)

def embed_query(q):
    return model.encode([q])[0]
