from pathlib import Path
import sqlite3

import sqlite_vec
from sklearn.feature_extraction.text import TfidfVectorizer

DOCS = Path(__file__).with_name("docs")


def chunks(folder=DOCS):
    for path in sorted(folder.glob("*.md")):
        for section in path.read_text(encoding="utf8").split("## "):
            if section.strip():
                title, body = section.strip().split("\n", 1)
                yield f"{path.name}#{title}", body.strip()


def embed(records):
    encoder = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectors = encoder.fit_transform(
        source.split("#", 1)[1] + " " + body for source, body in records
    )
    return encoder, vectors.toarray().astype("float32")


def index(db, records):
    encoder, vectors = embed(records)
    db.enable_load_extension(True)
    try:
        sqlite_vec.load(db)
    finally:
        db.enable_load_extension(False)
    db.execute(f"CREATE VIRTUAL TABLE passages USING vec0(v float[{vectors.shape[1]}] distance_metric=cosine)")
    db.executemany("INSERT INTO passages(rowid, v) VALUES (?, ?)",
                   [(i, v.tobytes()) for i, v in enumerate(vectors, 1)])
    return encoder


def search(db, encoder, records, question, k=3):
    query = encoder.transform([question])
    if not query.nnz:
        return []
    rows = db.execute(
        "SELECT rowid, distance FROM passages WHERE v MATCH ? AND k = ? ORDER BY distance",
        (query.toarray().astype("float32").tobytes(), k),
    )
    return [
        dict(source=records[i-1][0], text=records[i-1][1], score=round(1-distance, 4))
        for i, distance in rows if 1-distance >= 0.15
    ]


def retrieve(question):
    records = list(chunks())
    db = sqlite3.connect(":memory:")
    try:
        return search(db, index(db, records), records, question)
    finally:
        db.close()
