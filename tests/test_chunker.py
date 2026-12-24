from chunker import chunk_text, score


def test_short_text_is_one_chunk():
    assert chunk_text("hello world", 500, 100) == ["hello world"]
def test_empty_text_gives_no_chunks():
    assert chunk_text("",500,100) == []

def test_chunks_overlap():
    text = " ".join(f"w{i}" for i in range(200))
    chunks = chunk_text(text, 100, 30)
    assert len(chunks) > 1
    tail = chunks[0][-10:]
    assert tail in chunks[1]


def test_chunks_end_on_whole_words():
    text = "alpha beta gamma delta epsilon " * 40
    words = {"alpha", "beta", "gamma", "delta", "epsilon"}
    chunks = chunk_text(text, 100, 20)
    for c in chunks[:-1]:
        assert c.split()[-1] in words


def test_matching_chunk_scores_higher():
    question = "fee for SC ST candidates"
    good = "Rs. 500 for SC/ST candidates"
    bad = "Last date for submission of the application"
    assert score(question, good) > score(question, bad)
