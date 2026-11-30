"""Entry for make.fun's One Word Monday.

Writes a single word to /output/entry.txt. The word: "Snooze" —
the only negotiation Monday ever wins; five more minutes, granted
by the only manager who never says no. Standard library only.
"""

import os

WORD = "Snooze"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # One word, and the scorer accepts 1..16 characters.
    assert " " not in WORD and 1 <= len(WORD) <= 16, WORD
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
