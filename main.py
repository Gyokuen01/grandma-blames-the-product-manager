#!/usr/bin/env python3
"""Explain a modern job to Grandma in one line.

Writes a single deterministic sentence to entry.txt in the output
directory. The output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable for local tests.
The sentence is guarded before writing: exactly one line, at most
25 words, and 1-200 UTF-8 characters, so a careless edit can never
silently break the entry gate.
"""

import os
from pathlib import Path

SENTENCE = (
    "Grandma, I tell the cook, waiter, and dishwasher what dinner is, "
    "then everyone blames me when it's late — I'm a product manager."
)


def check(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate."""
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(sentence) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if len(sentence.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return sentence


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    line = check(SENTENCE)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
