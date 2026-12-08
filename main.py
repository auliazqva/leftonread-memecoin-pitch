"""One-Line Memecoin Pitch — $LEFTONREAD.

Writes the single pitch line to <MAKEFUN_OUTPUT_DIR>/entry.txt.
The line lives here as a string constant; nothing is fetched.
"""

import os

ENTRY = "$LEFTONREAD: the memecoin your ex inspired — no replies, no roadmap, no utility, just a chart that ghosts you back."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
