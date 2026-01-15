from fastapi import FastAPI
from rag_pipeline import rag_answer

app = FastAPI(title="FAISS GenAI Hallucination Demo")

@app.get("/ask")
def ask(question: str):
    return {
        "question": question,
        "response": rag_answer(question)
    }
