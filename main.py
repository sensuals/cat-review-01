"""One-star review of the owner's work-from-home setup, written by the cat.

The program writes a single short review to /output/entry.txt. The text is
fixed, so every run writes exactly the same bytes.
"""

import os

# The review: a house cat's verdict on the home office it has to share.
# Placeholder wording; the final line is locked after the candidate duels.
ENTRY = (
    "One star. My chair, my keyboard, my sunbeam, and somehow "
    "his job gets all three."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
