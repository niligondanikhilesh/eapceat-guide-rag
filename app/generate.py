import ollama

MODEL = "llama3.2:3b"

def build_prompt(question, chunks):
    context = ""
    for c in chunks:
        context += f"[Page {c['page']}]\n{c['text']}\n\n"
    return (
        "You answer questions about TG EAPCET using ONLY the context below.\n"
        "Rules:\n"
        "- Use only facts that appear in the context.\n"
        "- Mention the page number like (Page 4) after each fact.\n"
        "- If the context does not contain the answer, reply exactly: "
        "I could not find this in the document.\n"
        "- Keep the answer short.\n\n"
	"- Copy numbers exactly as written.If a number looks cut off or unclear, say it is unclear.\n"
	"- In fee tables, the words in brackets after an amount say WHO pays that amount. Match each amount to its brackets.\n"
	"- For 'who can apply' questions, list EVERY condition you find in the context, not only the first.\n"
	"- Some rules apply only to specific courses. Say which course a rule applies to. Never present a course-specific rule as applying to all candidates.\n"
        f"Context:\n{context}\n"
        f"Question: {question}\nAnswer:"
    )

def generate_answer(question, chunks):
    prompt = build_prompt(question, chunks)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
	options={"temperature": 0},
    )
    return response["message"]["content"]

if __name__ == "__main__":
    test_chunks = [
        {"page": 4, "text": "Rs. 500/- (for SC/ST & PH candidates for E or AP) Rs. 900/- (for others for E or AP)"}
    ]
    print(generate_answer("What is the fee for SC/ST candidates for one stream?", test_chunks))
    print("-----")
    print(generate_answer("Who is the chief minister of Telangana?", test_chunks))
