"""One-star review of the owner's work-from-home setup, written by the cat.

The program writes a single short review to /output/entry.txt. The text is
fixed, so every run writes exactly the same bytes.
"""

import os

# The review: a house cat's verdict on the home office it has to share.
# Locked after three rounds of pairwise duels against 72 rival candidates:
# the lap that vanishes when the camera turns on, and the owner who
# evicts the cat in the name of professionalism while wearing pajama pants.
ENTRY = (
    "His lap exists until the camera turns on. Then I'm evicted for "
    "professionalism by a man in pajama pants."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
