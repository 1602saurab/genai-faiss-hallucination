from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def normalize_query(query: str):
    prompt = f"""
Rewrite the following question into a clear, explicit factual query.

Question: {query}

Rewritten:
"""
    # lightweight trick: reuse embedding model similarity space
    return query.lower().replace("made", "created").replace("it", "the python language")
