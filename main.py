#!/usr/bin/env python3
"""The Printer Finally Answers.

Prints one line: the office printer's reply to everyone staring
at it. Also writes the line to /output/entry.txt for the grader,
which reads exactly that file.
"""

import os

# Weary, literal, faintly passive-aggressive: the joke is the
# threat (Wingdings) plus the count (11,204 sheets, zero thanks).
# Kept literal so the printed line is byte-identical to the text
# the grader reads.
LINE = (
    "Thump me again and I will print your 40-page report in "
    "Wingdings. I have fed 11,204 sheets and not one of them "
    "said thank you."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
