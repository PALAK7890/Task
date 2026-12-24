import argparse
import json
from pathlib import Path

from .retrieval import retrieve


def main():
    parser = argparse.ArgumentParser(description="Search the maintenance handbook")
    parser.add_argument("question")
    parser.add_argument("--model", type=Path, help="GGUF file for answer generation")
    args = parser.parse_args()
    hits = retrieve(args.question)
    result = {"question": args.question, "retrieved": hits}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
