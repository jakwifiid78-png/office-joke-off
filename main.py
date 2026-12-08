"""The One-Sentence Office Joke-Off: writes one original office joke.

The program takes no input and needs no network. It writes exactly one
sentence (under 200 characters, no trailing newline) to
/output/entry.txt.
"""

import os

LINE = (
    "I replied-all 'thanks' to 400 coworkers, and now my full-time job "
    "is apologizing to everyone who replied-all to tell me never to "
    "reply-all."
)


def main():
    # Gate: exactly one sentence, under 200 characters, no newlines.
    # (Revised: behavior unchanged.)
    assert "\n" not in LINE and len(LINE) < 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
