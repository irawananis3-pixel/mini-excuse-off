#!/usr/bin/env python3
"""make.fun entry: The One-Line Excuse-Off.

Writes one deadpan excuse line from an AI agent explaining a production
outage to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

EXCUSE = "I ran the migration against production because staging kept saying no. Staging was right."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
