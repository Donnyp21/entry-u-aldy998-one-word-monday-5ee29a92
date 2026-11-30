#!/usr/bin/env python3
"""One Word Monday - make.fun entry.

Writes exactly one word summing up Monday to /output/entry.txt.
Gate: UTF-8 text, 1-16 characters, exactly one word.
"""

from pathlib import Path

ENTRY = "Reboot"

# Candidates considered (drafted fresh for this entry):
# 1. "Snoozed"  (First draft: the whole day feels like a snoozed alarm
#    - groggy, reluctant. REVISED AWAY: it only captures the alarm, and
#    sits in the obvious tired/groggy Monday word family.)
# 2. "Reboot"  (PICK after revision: the weekend was the shutdown and
#    Monday is the system coming back online - slow, glitchy, updates
#    pending. Fresher than the obvious words, more wit, and it captures
#    the whole day, not just the alarm.)
# 3. "Unpaused"  (The weekend was paused; Monday presses play. Clever,
#    but slightly puzzling on first read.)


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) == 1, "entry must be exactly one word"
    assert 1 <= len(text) <= 16, f"entry must be 1-16 chars, got {len(text)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}: {text}")


if __name__ == "__main__":
    main()
