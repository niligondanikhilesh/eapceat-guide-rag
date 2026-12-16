from pypdf import PdfReader

def chunk_text(text, size, overlap):
  chunks = []
  step = size - overlap
  for start in range(0, len(text), step):
    chunks.append(text[start:start + size])
  return chunks

def load_chunks(pdf_path, size=500, overlap=100):
    reader = PdfReader(pdf_path)
    all_chunks = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        for piece in chunk_text(text, size, overlap):
            all_chunks.append({"source": pdf_path, "page": page_number, "text": piece})
    return all_chunks

def score(question, text):
    words = question.lower().split()    # split() cuts text into a list of words
    text = text.lower()
    count = 0
    for w in words:
        if w in text:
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

chunks = load_chunks("data/raw/eapcet_2026_counselling_notification.pdf")
result = best_chunk(chunks, "what is the fee for ST SC candidates")
print("Page:", result["page"])
print(result["text"])
