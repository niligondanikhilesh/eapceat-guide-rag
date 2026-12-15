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

chunks = load_chunks("data/raw/eapcet_2026_counselling_notification.pdf")
print("Total chunks:", len(chunks))
print(chunks[12]["page"], chunks[12]["text"][:80])
