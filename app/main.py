from fastapi import FastAPI
from rag import ask, load_all

app = FastAPI(title="TG EAPCET Guide")

chunks, vectors = load_all()      # runs once, when the server starts

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/ask")
def ask_endpoint(question: str):
    result = ask(question, chunks, vectors)
    sources = []
    for s in result["sources"]:
        sources.append({"page": s["page"], "text": s["text"][:300]})
    return {"answer": result["answer"], "sources": sources}
