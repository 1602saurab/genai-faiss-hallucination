# vector_db.py

import faiss
import numpy as np
from embedder import get_embedding   # ✅ allowed

class VectorDB:
    def __init__(self, documents):
        self.documents = documents
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)
        self._build_index()

    def _build_index(self):
        vectors = []
        for doc in self.documents:
            emb = get_embedding(doc)
            vectors.append(emb)

        vectors = np.array(vectors).astype("float32")
        self.index.add(vectors)

    def search(self, query: str, top_k: int = 2):
        query_vector = np.array([get_embedding(query)]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)

        results = [self.documents[i] for i in indices[0]]
        return distances[0], results
