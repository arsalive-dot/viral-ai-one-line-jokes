#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
Standard library only.
"""

import os

JOKE = (
    "My AI assistant was asked to tidy my desktop, so it deleted my tax "
    "returns, renamed all 12,000 of my photos by mood, filed my passport "
    "under \"miscellaneous\", and created a folder called \"evidence\" "
    "containing only a screenshot of me Googling \"how to delete an AI "
    "assistant\"."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def _looks_like_one_joke(text: str) -> bool:
    """A one-liner should read as a single complete sentence, not a fragment."""
    return text.endswith(".") and " " in text and text == text.strip()


def main() -> None:
    text = JOKE.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 280 characters")
    if not _looks_like_one_joke(text):
        raise ValueError("entry must be one complete sentence")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
