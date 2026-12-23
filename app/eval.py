from rag import ask, PDF_PATH, load_all

TESTS = [
    {"q": "what is the last date to apply without late fee", "must_contain": ["04-04-2026"]},
    {"q": "what is the fee for SC ST candidates for one stream", "must_contain": ["500"], "must_not_contain": ["Rs. 0"]},
    {"q": "what is the fee for other candidates for both streams", "must_contain": ["1,800"]},
    {"q": "when does the online application start", "must_contain": ["19-02-2026"]},
    {"q": "who is the captain of the indian cricket team", "must_contain": ["could not find"]},
    {"q": "what are the conditions to be eligible for TG EAPCET", "must_contain": ["Indian Nationality"]},
    {"q": "how are candidates ranked", "must_contain": ["normalized marks"]},
    {"q": "how do I submit the application form", "must_contain": ["online mode"]},
    {"q": "what is the minimum percentage of marks for eligibility", "must_contain": ["45"]},
    {"q": "what is the upper age limit for B.Tech Food Technology", "must_contain": ["22"]},
    {"q": "what is the local and non-local status requirement based on", "must_contain": ["1974"]},
]

if __name__ == "__main__":
    chunks, vectors = load_all()
    passed = 0
    for t in TESTS:
        answer = ask(t["q"], chunks, vectors)["answer"]
        answer_lower = answer.lower()
        ok = True
        for needle in t["must_contain"]:
            if needle.lower() not in answer_lower:
                ok = False
        for bad in t.get("must_not_contain", []):
            if bad.lower() in answer_lower:
                ok = False
        if ok:
            passed += 1
        print("PASS" if ok else "FAIL", "-", t["q"])
        if not ok:
            print("   got:", answer[:200].replace("\n", " "))
            print("   wanted:", t["must_contain"])
    print(f"\nScore: {passed}/{len(TESTS)}")
