#!/usr/bin/env python3
"""One Funny Line - make.fun entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

Craft note: the joke works because the smartwatch, not the runner, is the
authority in the room — it corrects the run, then files the whole workout
under 'fiction', so the punchline lands as a verdict, not a quip.
"""

import os

LINE = "I told my smartwatch I ran 5K, and it laughed, corrected my steps, and filed the workout under 'fiction'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
