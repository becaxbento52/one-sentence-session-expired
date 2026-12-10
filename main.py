#!/usr/bin/env python3
"""make.fun entry: Your Session Has Expired, the One-Line Version That Hurts.

Writes one line (84 characters, within the 1-199 limit) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only; deterministic:
the same bytes are written on every run. No trailing newline: the file holds
exactly the line, keeping the byte count minimal. The joke: the lost unsaved
work has moved on like a breakup — it is seeing other people now.
"""

import os

LINE = "Your session expired. Your unsaved work has moved on and is seeing other people now."


def main():
    # The bounty requires 1-199 characters: fail loudly instead of
    # writing an entry the judge would reject outright.
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(LINE)}")
    # The bounty wants exactly one line: no newline characters inside.
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be exactly one line")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
