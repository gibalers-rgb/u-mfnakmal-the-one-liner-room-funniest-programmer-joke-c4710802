#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single one-line programmer joke to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Why this line, against the published judge brief:
#  - One-line programmer joke every dev recognises from their own week
#    (the standup that eats the sprint it was meant to plan).
#  - The laugh turns on the last three words: "ended during it" reframes
#    a long meeting as long enough to outlast the sprint itself.
#  - Clear on first read, no jargon, no footnote, no second pass needed.
#  - Sounds like something said out loud at a desk, not a definition
#    with a pun bolted on. Every word works; cut any and the joke thins.
JOKE = "The standup ran so long the sprint ended during it."

MAX_CHARS = 140


def validate(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("joke is empty")
    if "\n" in stripped:
        raise ValueError("joke must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"joke is {len(stripped)} chars, over the {MAX_CHARS} cap")


def main() -> None:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
