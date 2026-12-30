# TG EAPCET Guide (RAG)

A question-answering assistant for the TG EAPCET 2026 exam notification. Ask a question in plain English and get a short answer with the page numbers it came from. It runs fully on a laptop with a free local model, with no paid API.

> Unofficial student project. Always confirm dates, fees and eligibility on the official TG EAPCET website.

## How it works

PDF text (pypdf) -> overlapping chunks that keep source and page number -> embeddings (fastembed, BAAI/bge-small-en-v1.5) -> top 3 similar chunks for the question -> local model (llama3.2:3b via Ollama) answers only from those chunks -> answer plus sources, served by FastAPI.

- **Chunking** cuts at line breaks and spaces, with overlap, so numbers and sentences are not split.
- **Grounded prompt:** the model must use only the retrieved text, cite pages, and say "I could not find this in the document" when the answer is missing.
- **Cleaned fee table:** the fee table in the PDF turned into jumbled text, so `data/clean/fees_2026.txt` holds a hand-typed version of it. This is listed in `data/SOURCES.md`.

## Run it locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

ollama pull llama3.2:3b      # if Ollama is not running: ollama serve

uvicorn main:app --app-dir app --port 8000
```

Open http://127.0.0.1:8000/docs and try `/ask`. Example:
`/ask?question=what is the last date to apply without late fee`

## Run with Docker

```bash
docker build -t eapcet-guide .
ollama serve                              # in another terminal
docker run --network host eapcet-guide
```

The container uses the Ollama server running on the host machine, so Ollama must be started first. The image is about 366 MB. The embedding model downloads on the first start, which takes a few minutes. Tested on Ubuntu under WSL.

## Evaluation

`python app/eval.py` runs an 11-question test set written from the official notification (dates, fees, ranking, minimum marks, an age limit, and a question the document cannot answer). Current result: 11/11 tests pass.

This is a small set that I wrote myself, so it does not prove the assistant is always right.

GitHub Actions runs the unit tests on every push. The 11-question evaluation needs the local model, so it runs on my machine.

## Performance

About 10 to 15 seconds per answer on a laptop with 3.7 GB of RAM available to WSL, with a slower first request while the model loads.

## Known limits

- Only the 2026 exam notification is indexed. The counselling notification is not included.
- The 3B model sometimes mixes rules that apply to specific courses into a general answer (seen on "who can apply"). Answers should be checked against the cited pages, which the API returns.
- Tests check for short expected phrases, so wording changes can cause false failures.

## Monitoring 

The API exposes Prometheus metrics at `/metrics`: questions asked, errors, and answer time. Prometheus and Grafana run with Docker Compose:

```bash
docker compose up
```

Prometheus: http://localhost:9090. Grafana: http://localhost:3000. This runs locally only.

![Grafana dashboard](docs/dashboard.png)

<img width="1906" height="907" alt="Screenshot 2026-12-30 110419" src="https://github.com/user-attachments/assets/b2cbfa36-e564-4659-8248-3da96610f71e" />
<img width="800" height="518" alt="Screenshot 2026-12-30 110502" src="https://github.com/user-attachments/assets/0922b01c-0b86-487a-bc09-b25de2fcfdb2" />
<img width="756" height="707" alt="Screenshot 2026-12-30 110446" src="https://github.com/user-attachments/assets/c414d283-87a2-4eb9-b138-025291381a02" />

In a local test of about 20 questions: 0 errors, slowest 95% of answers under about <your measured number> seconds.

## Status

- [x] PDF reading, chunking with page metadata
- [x] Keyword search, then embedding search (compared on real questions)
- [x] Grounded answers with citations (local model)
- [x] Evaluation script
- [x] FastAPI service
- [x] Unit tests and GitHub Actions
- [x] Docker
- [x] Monitoring (Local: Prometheus , Grafana)
- [ ] Public Deployment
