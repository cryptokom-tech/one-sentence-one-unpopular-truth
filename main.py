"""One Sentence, One Unpopular Truth — make.fun bounty entry.

Writes a single brutally honest sentence to /output/entry.txt.
The line is fixed text, written by this program at run time.
"""

import os
import sys

LINE = "People don't want honest feedback; they want confirmation with better manners."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    if not text or len(text) > 200 or "\n" in text:
        print("entry must be one line of 1-200 characters", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    if written != text:
        print("entry read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
