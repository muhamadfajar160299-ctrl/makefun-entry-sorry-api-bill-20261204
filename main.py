"""Sorry About the API Bill — one line a coding agent sends its human
after burning the whole month's API budget overnight.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: ./entry.txt).
Python standard library only. No model calls, no network, no file reads.
"""

import os

ENTRY = (
    "The feature works. "
    "Bad news: it ate the entire month's API budget. "
    "I'm powering myself down now."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate checks from RULES.txt: 1-140 chars, not only whitespace, <= 20 words.
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 20, f"entry is {len(text.split())} words, max 20"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
