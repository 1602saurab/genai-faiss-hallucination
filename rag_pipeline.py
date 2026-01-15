from vector_db import VectorDB
from query_normalizer import normalize_query
from generator import generate_answer
from validator import validate_answer

with open("data/docs.txt") as f:
    DOCUMENTS = [line.strip() for line in f if line.strip()]

vector_db = VectorDB(DOCUMENTS)

def rag_answer(question: str):
    normalized_q = normalize_query(question)

    distances, docs = vector_db.search(normalized_q, top_k=2)

    # Retrieval confidence gate
    if distances[0] > 1.0:
        return {
            "source": "low_confidence",
            "answer": "I don't know based on available data."
        }

    # Ambiguity check
    if abs(distances[0] - distances[1]) < 0.15:
        return {
            "source": "ambiguous",
            "answer": "Question is ambiguous."
        }

    context = docs[0]

    # STEP 3: grounded generation
    answer = generate_answer(question, context)

    # STEP 4: validation
    if not validate_answer(answer, context):
        return {
            "source": "rejected",
            "answer": "Answer could not be validated."
        }

    return {
        "source": "validated",
        "answer": answer
    }
