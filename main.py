"""One-line excuse for sleeping through the alarm: a dream meeting.

Writes exactly one sentence to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os

LINE = (
    "I wasn't asleep; I was in a meeting with my dreams "
    "and the alarm wasn't on the invite list."
)


MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
