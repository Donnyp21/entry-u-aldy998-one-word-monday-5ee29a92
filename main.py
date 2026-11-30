"""One Word Monday.

Writes one word to /output/entry.txt: the single word that sums up Monday.
The pick is "Uncaffeinated" — the Monday feeling everyone recognises at
once, before coffee, with a little wit in it instead of the flat obvious
"tired". Draft alternatives considered and rejected: "Mondaying" (playful,
but names the day rather than the feeling) and "Rebooting" (a slow-start
metaphor, but reads as a status, not a feeling). One word, 13 characters,
inside the 1 to 16 character gate. The guard now also rejects any hidden
whitespace, so the file can only ever hold the single word.
"""

import os

LINE = "Uncaffeinated"

# The gate allows 1 to 16 characters; fail loudly instead of submitting invalid.
MAX_CHARS = 16
assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters, cap is {MAX_CHARS}"
assert LINE.strip() == LINE and " " not in LINE and "\n" not in LINE, "entry must be exactly one word"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
