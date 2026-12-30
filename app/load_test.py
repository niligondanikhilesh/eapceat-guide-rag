import time
import urllib.parse
import urllib.request

QUESTIONS = [
    "what is the last date to apply without late fee",
    "what is the fee for SC ST candidates for one stream",
    "when does the online application start",
    "how are candidates ranked",
    "what is the minimum percentage of marks for eligibility",
]

for q in QUESTIONS:
    url = "http://127.0.0.1:8000/ask?" + urllib.parse.urlencode({"question": q})
    start = time.time()
    with urllib.request.urlopen(url, timeout=300) as r:
        r.read()
    print(round(time.time() - start, 1), "s -", q)
