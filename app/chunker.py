from pypdf import PdfReader

def chunk_text(text, size, overlap):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        if end < len(text):
            cut = text.rfind("\n", start, end)       # last line break in this window
            if cut == -1 or cut <= start + overlap:
                cut = text.rfind(" ", start, end)    # otherwise the last space
            if cut > start + overlap:
                end = cut
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks

def load_chunks(pdf_path, size=800, overlap=150):
    reader = PdfReader(pdf_path)
    all_chunks = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        for piece in chunk_text(text, size, overlap):
            all_chunks.append({"source": pdf_path, "page": page_number, "text": piece})
    return all_chunks

def words_of(text):
    cleaned = ""
    for ch in text.lower():
        if ch.isalnum():        # True for letters and digits
            cleaned = cleaned + ch
        else:
            cleaned = cleaned + " "
    return cleaned.split()

stop_words = ["the", "for", "is", "a", "of", "to", "and", "what", "who", "can", "in", "on"]

def score(question, text):
    question_words = words_of(question)
    text_words = words_of(text)
    count = 0
    for w in question_words:
        if w not in stop_words and w in text_words:
            count += 1
    return count

def best_chunk(chunks, question):
    best = None
    best_score = 0
    for chunk in chunks:
        s = score(question, chunk["text"])
        if s > best_score:
            best_score = s
            best = chunk
    return best

def get_score(item):
    return item["score"]

def top_chunks(chunks, question, n=3):
    scored = []
    for chunk in chunks:
        s = score(question, chunk["text"])
        scored.append({"score": s, "page": chunk["page"], "text": chunk["text"]})
    ordered = sorted(scored, key=get_score, reverse=True)
    return ordered[:n]

if __name__ == "__main__":
    chunks = load_chunks("data/raw/eapcet_2026_counselling_notification.pdf")
    results = top_chunks(chunks, "eligibility for engineering")
    for r in results:
        print("Page:", r["page"], "Score:", r["score"])
        print(r["text"][:150])
        print("-----")
