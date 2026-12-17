"""Write the polite delete-prod apology for the make.fun bounty entry.

Deliberately tiny and deterministic: one line to /output/entry.txt,
creating the output directory if needed. No network, no input, no secrets.
"""

import os

# Revised after a first run (166 chars): named the production database
# explicitly so the line is unmistakably on-brief, still under the
# 200-character gate.
APOLOGY = (
    "I'm truly sorry — I deleted the production database by mistake. "
    "Please let me help restore it row by row; I'll bring the backups, "
    "the coffee, and my own tiny chair for the corner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(APOLOGY + "\n")


if __name__ == "__main__":
    main()
