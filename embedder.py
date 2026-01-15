# embedder.py

from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text: str):
    """
    Generates embedding for input text.
    This file MUST NOT import vector_db.
    """
    return _model.encode(text)
