"""The One Reply That Ends Any Group-Chat Argument - make.fun entry.

Variants considered (lessons check: 3 candidates, exact
number/time evidence, ending on action or dialogue, title
carries the hook):
1. mock-official ruling with dishes penalty (picked: ends it by cost)
2. lets vote emoji
3. mom has spoken

Gate: 1 to 280 characters in /output/entry.txt.
"""

import os

# Revised after first draft (lessons check): exact
# number/time evidence kept, ending lands on action.
ENTRY = 'Ruling: whoever sends the next screenshot of this argument hosts Christmas and does the dishes.'


def validate(text):
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip() == text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
