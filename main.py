#!/usr/bin/env python3
"""Entry for The One Reply That Ends Any Group-Chat Argument.

Writes the one reply to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "I'm screenshotting this for the wedding slideshow, "
    "so choose your next message accordingly."
)


MAX_WORDS = 25
ANCHORS = ("screenshotting", "wedding slideshow", "accordingly")


def validate(line: str) -> str:
    """Normalise whitespace and enforce the contest gate.

    The gate is a single message of 25 words or fewer. The anchors are
    the load-bearing beats of the joke: the screenshot, the wedding
    slideshow it is destined for, and the polite threat that closes it.
    """
    normalised = " ".join(line.split())
    if "\n" in normalised or not normalised:
        raise ValueError("entry must be one non-empty line")
    words = normalised.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, gate is {MAX_WORDS}")
    lowered = normalised.lower()
    missing = [a for a in ANCHORS if a not in lowered]
    if missing:
        raise ValueError(f"entry lost its anchor(s): {', '.join(missing)}")
    return normalised


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
