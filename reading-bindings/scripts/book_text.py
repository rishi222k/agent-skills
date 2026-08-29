#!/usr/bin/env python3
"""Extract page-delimited PDF text or locate a phrase in a PDF."""

from __future__ import annotations

import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

try:
    import pdfplumber
except ImportError as exc:  # pragma: no cover - environment diagnostic
    raise SystemExit(
        "pdfplumber is required. Use the bundled workspace Python or install pdfplumber."
    ) from exc


def normalize(text: str) -> str:
    table = str.maketrans({
        "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
        "\u2013": "-", "\u2014": "-", "\u2026": "...",
    })
    text = text.translate(table).lower()
    text = re.sub(r"[^a-z0-9']+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def page_texts(path: Path) -> list[str]:
    if path.suffix.lower() != ".pdf":
        raise SystemExit(f"Unsupported file type: {path.suffix or '(none)'}; expected PDF")
    with pdfplumber.open(path) as pdf:
        return [(page.extract_text() or "") for page in pdf.pages]


def excerpt(text: str, terms: list[str], width: int = 600) -> str:
    lowered = text.lower()
    positions = [lowered.find(term.lower()) for term in terms if term]
    positions = [position for position in positions if position >= 0]
    center = min(positions) if positions else 0
    start = max(0, center - width // 3)
    end = min(len(text), start + width)
    snippet = text[start:end].strip()
    if start:
        snippet = "..." + snippet
    if end < len(text):
        snippet += "..."
    return snippet


def search_pages(pages: list[str], query: str, top: int) -> list[dict[str, object]]:
    qnorm = normalize(query)
    if not qnorm:
        raise SystemExit("Search query is empty after normalization")
    terms = [term for term in qnorm.split() if len(term) >= 4]
    ranked: list[tuple[float, int, str]] = []
    for index, text in enumerate(pages, 1):
        pnorm = normalize(text)
        if qnorm in pnorm:
            score = 1.0
        else:
            overlap = sum(1 for term in set(terms) if term in pnorm)
            token_score = overlap / max(1, len(set(terms)))
            query_len = len(qnorm)
            best_ratio = 0.0
            if token_score > 0:
                words = pnorm.split()
                qwords = qnorm.split()
                window_size = max(4, len(qwords) + 5)
                for start in range(0, len(words), max(1, window_size // 3)):
                    window = " ".join(words[start:start + window_size])
                    best_ratio = max(best_ratio, SequenceMatcher(None, qnorm, window).ratio())
            score = 0.7 * token_score + 0.3 * best_ratio
        if score > 0:
            ranked.append((score, index, text))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [
        {
            "pdf_page": page,
            "score": round(score, 4),
            "context": excerpt(text, terms),
        }
        for score, page, text in ranked[:top]
    ]


def cmd_extract(args: argparse.Namespace) -> None:
    pages = page_texts(args.book)
    output = args.output
    with output.open("w", encoding="utf-8") as stream:
        for index, text in enumerate(pages, 1):
            stream.write(f"\n===== PDF PAGE {index} =====\n{text}\n")
    print(json.dumps({"book": str(args.book), "pages": len(pages), "output": str(output)}))


def cmd_search(args: argparse.Namespace) -> None:
    pages = page_texts(args.book)
    result = {
        "book": str(args.book),
        "query": args.query,
        "pages": len(pages),
        "matches": search_pages(pages, args.query, args.top),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    sub = root.add_subparsers(dest="command", required=True)

    extract_parser = sub.add_parser("extract", help="write page-delimited PDF text")
    extract_parser.add_argument("book", type=Path)
    extract_parser.add_argument("--output", type=Path, required=True)
    extract_parser.set_defaults(func=cmd_extract)

    search_parser = sub.add_parser("search", help="find a phrase and show ranked page context")
    search_parser.add_argument("book", type=Path)
    search_parser.add_argument("query")
    search_parser.add_argument("--top", type=int, default=5)
    search_parser.set_defaults(func=cmd_search)
    return root


def main() -> None:
    args = parser().parse_args()
    if not args.book.is_file():
        raise SystemExit(f"Book not found: {args.book}")
    args.func(args)


if __name__ == "__main__":
    main()
