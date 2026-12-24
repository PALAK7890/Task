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
