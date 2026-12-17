import numpy as np
from fastembed import TextEmbedding

model = TextEmbedding("BAAI/bge-small-en-v1.5")

questions = [
    "who is eligible to apply for TG EAPCET",
    "what is the fee for other candidates",
    "when is the last date to apply",
]
sentences = [
    "Eligibility Criteria to appear for TG EAPCET",
    "Last date for submission of online application",
    "Fee is Rs. 900 for other candidates",
    "Candidates should have passed the intermediate exam",
]

def similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

sentence_vectors = list(model.embed(sentences))

for question in questions:
    question_vector = list(model.embed([question]))[0]
    print("\nQUESTION:", question)
    for sentence, vector in zip(sentences, sentence_vectors):
        print(round(similarity(question_vector, vector), 3), sentence)
