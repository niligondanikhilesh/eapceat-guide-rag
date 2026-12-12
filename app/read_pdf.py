from pypdf import PdfReader

reader = PdfReader("data/raw/eapcet_2026_counselling_notification.pdf")
print("Pages:", len(reader.pages))
print(reader.pages[0].extract_text()[:500])

def chunk_text(text,size, overlap):
  chunks = []
  step = size - overlap
  for start in range(0,len(text),step):
    chunks.append(text[start:start + size])
  return chunks

chunks = chunk_text(reader.pages[0].extract_text(), 500, 100)
print(len(chunks))
print(chunks[0][-50:])
print(chunks[1][:150])
