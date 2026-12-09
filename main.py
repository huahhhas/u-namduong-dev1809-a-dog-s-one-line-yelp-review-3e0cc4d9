"""A Dog's One-Line Yelp Review - make.fun bounty entry.

Writes one line: a dog's Yelp review of the vacuum cleaner.
"""
import os

ENTRY = (
    "The vacuum: 1/5 stars. It steals my crumbs, screams at nothing, "
    "and has never once played fetch. I reported it to the mailman. "
    "He ignored me too."
)


def main():
    # Self-check: the gate wants 1-200 UTF-8 characters, one line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
