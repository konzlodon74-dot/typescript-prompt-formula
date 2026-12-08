"""One-shot TypeScript prompt formula entry.

Writes the single-sentence prompt formula to /output/entry.txt.
The sentence is the whole file content: one sentence, under 280
characters, written exactly as specified by the bounty brief.
"""

import os

SENTENCE = (
    "Write the prompt like a spec, not a wish: name the exact output, "
    "show one example of it done right, forbid everything else, and let "
    "the model fill only the blanks you left."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the formula sentence to path, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


def main():
    write_entry()


if __name__ == "__main__":
    main()
