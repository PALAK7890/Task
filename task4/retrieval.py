import sqlite3
from pathlib import Path

import sqlite_vec
from sklearn.feature_extraction.text import TfidfVectorizer

DOCS = Path(__file__).with_name("docs")


def chunks(folder=DOCS):
    """Keep each procedure intact and retain its filename and heading for citations."""
    for path in sorted(folder.glob("*.md")):
        for section in path.read_text(encoding="utf8").split("## "):
            if section.strip():
                title, body = section.strip().split("\n", 1)
                yield f"{path.name}#{title}", body.strip()


def embed(records):
    """Fit a shared vocabulary on procedure titles and bodies for later query encoding."""
    encoder = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectors = encoder.fit_transform(
        source.split("#", 1)[1] + " " + body for source, body in records
    )
    return encoder, vectors.toarray().astype("float32")


def index(db, records):
    """Store float32 vectors with one-based row IDs pointing into the passage list."""
    encoder, vectors = embed(records)
    db.enable_load_extension(True)
    try:
        sqlite_vec.load(db)
    finally:
        db.enable_load_extension(False)
    db.execute(
        "CREATE VIRTUAL TABLE passages USING vec0("
        f"v float[{vectors.shape[1]}] distance_metric=cosine)"
    )
    db.executemany(
        "INSERT INTO passages(rowid, v) VALUES (?, ?)",
        [(i, v.tobytes()) for i, v in enumerate(vectors, 1)],
    )
    return encoder


def search(db, encoder, records, question, k=3):
    query = encoder.transform([question])
    # Cosine similarity is undefined when no query term occurs in the handbook.
    if not query.nnz:
        return []
    rows = db.execute(
        "SELECT rowid, distance FROM passages WHERE v MATCH ? AND k = ? ORDER BY distance",
        (query.toarray().astype("float32").tobytes(), k),
    )
    hits = []
    for row_id, distance in rows:
        similarity = 1 - distance
        if similarity >= 0.15:
            source, text = records[row_id - 1]
            hits.append({"source": source, "text": text, "score": round(similarity, 4)})
    return hits


def retrieve(question):
    records = list(chunks())
    db = sqlite3.connect(":memory:")
    try:
        return search(db, index(db, records), records, question)
    finally:
        db.close()
