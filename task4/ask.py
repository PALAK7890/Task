import argparse
import json
from pathlib import Path

from .answer import answer
from .retrieval import retrieve


def main():
    parser = argparse.ArgumentParser(description="Search the maintenance handbook")
    parser.add_argument("question")
    parser.add_argument("--model", type=Path, help="GGUF file for answer generation")
    args = parser.parse_args()
    hits = retrieve(args.question)
    result = {"question": args.question, "retrieved": hits}
    if args.model:
        result.update(answer(args.question, hits, args.model))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
