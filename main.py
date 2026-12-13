"""Sync With My Resignation — make.fun one-line-to-your-boss entry.

Draft shape (learned from earlier finals):
- Counted repetition: a 7 a.m. sync, moved twice, then a review.
- Persona: the employee speaking in first person, unsent and exact.
- Not the first idea: not a generic "my boss is bad" line — the
  father's surgery and the 'low energy' label make it specific.
- Turn: the final clause is a human consequence — sync with my
  resignation — reusing the boss's own word against him.
"""

import os

ENTRY = (
    "You booked a 7 a.m. 'quick sync' during my father's surgery, "
    "moved it twice, then marked me 'low energy' in my review; "
    "next time, sync with my resignation."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")


def main():
    validate_entry(ENTRY, 200)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
