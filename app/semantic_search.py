import numpy as np
from fastembed import TextEmbedding
from chunker import load_chunks, get_score

model = TextEmbedding("BAAI/bge-small-en-v1.5")

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def build_vectors(chunks):
    texts = []
    for chunk in chunks:
        texts.append(chunk["text"])
    return list(model.embed(texts))

def search(chunks, vectors, question, n=5):
    question_vector = list(model.embed([question]))[0]
    scored = []
    for chunk, vector in zip(chunks, vectors):
        scored.append({
            "score": similarity(question_vector, vector),
            "page": chunk["page"],
            "text": chunk["text"],
        })
    ordered = sorted(scored, key=get_score, reverse=True)
    return ordered[:n]

if __name__ == "__main__":
    chunks = load_chunks("data/raw/eapcet_2026_counselling_notification.pdf")
    vectors = build_vectors(chunks)

    questions = [
        "who can apply",
        "who is eligible to apply for engineering",
        "what is the fee for SC ST candidates",
    ]
    for question in questions:
        print("\nQUESTION:", question)
        for r in search(chunks, vectors, question):
            print("Page:", r["page"], "Score:", round(r["score"], 3))
            print(r["text"][:150])
            print("-----")
