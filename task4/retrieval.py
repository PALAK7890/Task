import re
import sqlite3
from contextlib import closing
from pathlib import Path

import sqlite_vec
from sklearn.feature_extraction.text import TfidfVectorizer

DOCS = Path(__file__).with_name("docs")
MIN_SIMILARITY = 0.15


def chunks(folder=DOCS):
    for path in sorted(folder.glob("*.md")):
        markdown = path.read_text(encoding="utf-8")
        sections = re.split(r"^##[ \t]+", markdown, flags=re.MULTILINE)
        for section in sections[1:]:
            title, _, body = section.partition("\n")
            if title.strip() and body.strip():
                yield f"{path.name}#{title.strip()}", body.strip()


def build_index(db, passages):
    encoder = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    documents = [f"{source.split('#', 1)[1]} {text}" for source, text in passages]
    vectors = encoder.fit_transform(documents).toarray().astype("float32")

    db.enable_load_extension(True)
    try:
        sqlite_vec.load(db)
    finally:
        db.enable_load_extension(False)

    db.execute(f"""
        CREATE VIRTUAL TABLE passages USING vec0(
            embedding float[{vectors.shape[1]}] distance_metric=cosine,
            +source text,
            +body text
        )
    """)
    for (source, text), vector in zip(passages, vectors, strict=True):
        db.execute(
            "INSERT INTO passages (embedding, source, body) VALUES (?, ?, ?)",
            (vector.tobytes(), source, text),
        )
    return encoder


def search(db, encoder, question, k=3):
    query = encoder.transform([question])
    # An all-zero vector has no cosine similarity.
    if query.nnz == 0:
        return []

    rows = db.execute(
        """
        SELECT source, body, distance FROM passages
        WHERE embedding MATCH ? AND k = ?
        ORDER BY distance
        """,
        (query.toarray().astype("float32").tobytes(), k),
    )
    hits = []
    for source, text, distance in rows:
        similarity = 1 - distance
        if similarity >= MIN_SIMILARITY:
            hits.append({"source": source, "text": text, "score": round(similarity, 4)})
    return hits


def retrieve(question, folder=DOCS):
    passages = list(chunks(folder))
    if not passages:
        return []

    with closing(sqlite3.connect(":memory:")) as db:
        encoder = build_index(db, passages)
        return search(db, encoder, question)
