#!/usr/bin/env python3
"""Query the FRU OKF knowledge bundle using a local Ollama model.

Usage:
    python query.py "How does fingerprint capture work?"
    python query.py --list
    python query.py "..." --top 5 --show-context
    python query.py "..." --model qwen2.5:7b
"""

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import requests
import yaml

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
DEFAULT_MODEL = "qwen2.5:7b"
DEFAULT_API_BASE = "http://localhost:11434"

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)
WORD_RE = re.compile(r"[a-z0-9]+")


@dataclass
class Page:
    path: Path
    frontmatter: dict
    body: str

    @property
    def title(self) -> str:
        return self.frontmatter.get("title", self.path.stem)

    @property
    def tags(self) -> list:
        return self.frontmatter.get("tags", []) or []

    @property
    def description(self) -> str:
        return self.frontmatter.get("description", "")


def load_pages(knowledge_dir: Path = KNOWLEDGE_DIR) -> list:
    pages = []
    for md_path in sorted(knowledge_dir.rglob("*.md")):
        if md_path.name == "index.md":
            continue
        text = md_path.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        if not match:
            continue
        frontmatter = yaml.safe_load(match.group(1)) or {}
        body = match.group(2).strip()
        pages.append(Page(path=md_path, frontmatter=frontmatter, body=body))
    return pages


def tokenize(text: str) -> set:
    return set(WORD_RE.findall(text.lower()))


def score_page(page: Page, question_words: set) -> float:
    title_words = tokenize(page.title)
    tag_words = tokenize(" ".join(page.tags))
    desc_words = tokenize(page.description)
    body_words = tokenize(page.body)

    score = 0.0
    score += 5.0 * len(question_words & title_words)
    score += 4.0 * len(question_words & tag_words)
    score += 2.0 * len(question_words & desc_words)
    score += 1.0 * len(question_words & body_words)
    return score


def retrieve(question: str, pages: list, top_n: int) -> list:
    question_words = tokenize(question)
    scored = [(score_page(p, question_words), p) for p in pages]
    scored = [(s, p) for s, p in scored if s > 0]
    scored.sort(key=lambda sp: sp[0], reverse=True)
    return [p for _, p in scored[:top_n]]


def build_prompt(question: str, pages: list) -> str:
    context_parts = []
    for page in pages:
        rel = page.path.relative_to(KNOWLEDGE_DIR.parent)
        context_parts.append(f"# Source: {rel}\n\n{page.body}")
    context = "\n\n---\n\n".join(context_parts)
    return (
        "You are answering questions about the FRU biometric kiosk project, "
        "using only the documentation excerpts below. If the excerpts don't "
        "contain the answer, say so instead of guessing.\n\n"
        f"{context}\n\n---\n\nQuestion: {question}\nAnswer:"
    )


def ask_ollama(prompt: str, model: str, api_base: str) -> str:
    resp = requests.post(
        f"{api_base}/api/chat",
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?", help="Question to ask")
    parser.add_argument("--list", action="store_true", help="List all known pages")
    parser.add_argument("--top", type=int, default=3, help="Number of pages to retrieve (default 3)")
    parser.add_argument("--show-context", action="store_true", help="Print the exact context sent to the model")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Ollama model name (default {DEFAULT_MODEL})")
    parser.add_argument("--api-base", default=DEFAULT_API_BASE, help=f"Ollama API base URL (default {DEFAULT_API_BASE})")
    args = parser.parse_args()

    pages = load_pages()

    if args.list:
        for page in pages:
            rel = page.path.relative_to(KNOWLEDGE_DIR.parent)
            print(f"{rel}  —  {page.title}  [{', '.join(page.tags)}]")
        return

    if not args.question:
        parser.error("a question is required unless --list is given")

    matches = retrieve(args.question, pages, args.top)
    if not matches:
        print("No matching pages found for that question.", file=sys.stderr)
        sys.exit(1)

    print("Retrieved pages:", file=sys.stderr)
    for page in matches:
        rel = page.path.relative_to(KNOWLEDGE_DIR.parent)
        print(f"  - {rel} ({page.title})", file=sys.stderr)

    prompt = build_prompt(args.question, matches)
    if args.show_context:
        print("\n=== Context sent to model ===\n", file=sys.stderr)
        print(prompt, file=sys.stderr)
        print("\n=============================\n", file=sys.stderr)

    try:
        answer = ask_ollama(prompt, args.model, args.api_base)
    except requests.exceptions.ConnectionError:
        print(
            f"Could not reach Ollama at {args.api_base}. "
            "Start it with `ollama serve` in another terminal.",
            file=sys.stderr,
        )
        sys.exit(1)

    print(answer)


if __name__ == "__main__":
    main()
