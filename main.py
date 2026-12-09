"""The One-Sentence Office Joke-Off entry.

Writes one original joke about office life (exactly one sentence,
under 200 characters) to /output/entry.txt (falling back to a local
output/ folder).
"""

import os

LINE = (
    "I asked IT to fix my computer, so they sent me a ticket number, "
    "a survey about the ticket, and a reminder to rate the survey."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.count(".") == 1  # exactly one sentence
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
