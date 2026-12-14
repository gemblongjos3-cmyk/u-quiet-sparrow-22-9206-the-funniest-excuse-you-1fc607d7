"""Entry for make.fun's "The Funniest Excuse You Overslept With".

One line, at most 120 characters. Panel winner K4, combined
56/60 (Gemini 4 Hydrogen first pick, Gemini 3.6 Flash second).

Rubric notes: 64 characters, three beats — woke at 7, blinked
"professionally", 9:40. The adverb does all the work: it makes
the blink sound like a skill performed correctly, which is
exactly why it cost two hours and forty minutes. Revision
kept the winner text unchanged; 64 of 120 characters used.
"""

import os

ENTRY = """Sorry — I woke up at 7, blinked professionally, and it was 9:40."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
