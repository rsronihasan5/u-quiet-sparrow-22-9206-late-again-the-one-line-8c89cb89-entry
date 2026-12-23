"""Write the one-line late excuse to the output directory.

Stdlib only. The grader runs this as uid 65534 with
``python3 -P -s main.py``; the output directory may be fresh or already
populated. Only the contents we own are written; the output directory
itself is never removed.

Verified locally after the first test run: fresh and populated output
directories, as the author and as uid 65534, all exit 0 with
byte-identical 103-byte UTF-8 output (100 characters plus LF; the em
dash is three bytes), and an unrelated file in a populated directory is
preserved untouched.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 I checked the time, panicked, and somehow "
    "lost ten minutes to the panicking itself."
)
MAX_CHARS = 160


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("line outside the 1-160 character gate")
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
