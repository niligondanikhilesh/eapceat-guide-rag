import time
from fastapi import FastAPI
from prometheus_client import Counter, Histogram, make_asgi_app
from rag import ask, load_all

app = FastAPI(title="TG EAPCET Guide")

QUESTIONS = Counter("eapcet_questions_total", "Questions asked")
ERRORS = Counter("eapcet_errors_total", "Questions that failed")
LATENCY = Histogram(
    "eapcet_answer_seconds",
    "Seconds taken to answer a question",
    buckets=(2, 5, 10, 15, 20, 30, 60, 120),
)

app.mount("/metrics", make_asgi_app())

chunks, vectors = load_all()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ask")
def ask_endpoint(question: str):
    QUESTIONS.inc()
    start = time.time()
    try:
        result = ask(question, chunks, vectors)
    except Exception:
        ERRORS.inc()
        raise
    LATENCY.observe(time.time() - start)
    sources = []
    for s in result["sources"]:
        sources.append({"page": s["page"], "text": s["text"][:300]})
    return {"answer": result["answer"], "sources": sources}
