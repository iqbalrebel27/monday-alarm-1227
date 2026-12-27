"""Breakfast in Bed — one-line Monday excuse for make.fun.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (the file the
judge reads), defaulting to /output when the variable is unset.
"""

import os

ENTRY = "Sorry I'm late: my alarm died at 6:01, so my toddler took over and woke me at 8:47 by pressing a cold waffle to my face — breakfast in bed."


def main():
    assert len(ENTRY) == 139, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
