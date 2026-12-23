from chunker import load_chunks
from semantic_search import build_vectors, search
from generate import generate_answer

PDF_PATH = "data/raw/eapcet_2026_counselling_notification.pdf"

def ask(question, chunks, vectors, n=3):
    top = search(chunks, vectors, question, n=n)
    answer = generate_answer(question, top)
    return {"answer": answer, "sources": top}

def load_all():
    chunks = load_chunks(PDF_PATH)
    with open("data/clean/fees_2026.txt") as f:
        chunks.append({"source": "fees_2026.txt", "page": 4, "text": f.read()})
    return chunks, build_vectors(chunks)

if __name__ == "__main__":
    chunks = load_chunks(PDF_PATH)
    with open("data/clean/fees_2026.txt") as f:
      fee_text = f.read()
    chunks.append({"source": "fees_2026.txt", "page": 4, "text": fee_text})
    vectors = build_vectors(chunks)

    questions = [
        "who can apply",
        "what is the fee for SC ST candidates",
        "what is the last date to apply without late fee",
    ]
    for question in questions:
        result = ask(question, chunks, vectors)
        print("\nQUESTION:", question)
        print("ANSWER:", result["answer"])
        print("SOURCES (pages):", [s["page"] for s in result["sources"]])
