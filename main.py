"""The One-Sentence Office Joke-Off entry.

Writes one original joke about office life (exactly one sentence,
under 200 characters) to /output/entry.txt (falling back to a local
output/ folder).
"""

import os

LINE = (
    "The office plant has survived three managers, two layoffs, and "
    "one fire drill, which makes it the most senior employee we have."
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
