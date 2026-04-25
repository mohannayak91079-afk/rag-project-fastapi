
import faiss, os, pickle
import numpy as np

class VectorStore:
    def __init__(self, dim=384):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []
        self.metadata = []

    def add(self, embeddings, texts, metadatas):
        self.index.add(np.array(embeddings))
        self.texts.extend(texts)
        self.metadata.extend(metadatas)

    def search(self, emb, k=3):
        D,I = self.index.search(np.array([emb]), k)
        return [{"text": self.texts[i], "metadata": self.metadata[i]} for i in I[0]]

    def save(self):
        os.makedirs("data", exist_ok=True)
        faiss.write_index(self.index, "data/index.faiss")
        with open("data/meta.pkl","wb") as f:
            pickle.dump((self.texts, self.metadata), f)

    def load(self):
        if os.path.exists("data/index.faiss"):
            self.index = faiss.read_index("data/index.faiss")
            with open("data/meta.pkl","rb") as f:
                self.texts, self.metadata = pickle.load(f)
