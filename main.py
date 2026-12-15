#!/usr/bin/env python3
"""One-line excuse for missing a 9 AM call.

Writes a single deterministic excuse to /output/entry.txt.
The gate allows 1 to 120 UTF-8 characters, not only whitespace.
"""

import os

ENTRY = (
    "Sorry, missed the 9 AM call — my cat was napping on my phone, "
    "and her paw declined you twice. Very politely."
)
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must be one line with no control characters")
    # Round-trip through UTF-8 so the gate's encoding check cannot fail.
    text.encode("utf-8").decode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
