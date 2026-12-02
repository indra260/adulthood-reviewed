#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes the one-sentence store review of being an adult to
/output/entry.txt.

The line: a one-star review from a buyer who paid for freedom and got
bills, a bad back, and a subscription to being tired forever instead.
The store-review voice is kept the whole way through ("One star. I
bought... it arrived..."), the joke names three specific adult truths,
and the punchline — a subscription to being tired forever — lands on
the last word.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: 123 characters, 22 words, one line. A one-star review:
# freedom was the product ordered; bills, a bad back and permanent
# tiredness were what actually arrived.
ENTRY = (
    "One star. I bought adulthood for the freedom; it arrived with "
    "bills, a bad back, and a subscription to being tired forever."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words, got %d"
                         % len(text.split()))
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
