#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM.

Writes one line of comedy -- a text message from an empty desk mug
at 3 PM begging its drinker for a refill -- to /output/entry.txt
(or ./output/entry.txt when /output is not available).
"""

import os


def compose_line() -> str:
    # The mug texts like a slightly neglected coworker: lowercase,
    # timestamp first, a little dramatic about being empty all day.
    # Sharper twist: the mug resorts to gentle blackmail -- it heard
    # the drinker promise "one more" hours ago, and the desk plant
    # is a witness. Begging, but with leverage.
    return (
        "3:02pm — ur mug here. empty since 9, now just holding vibes "
        "and judgment. refill me or i tell the desk plant u whispered "
        "'one more' at 8:59"
    )


def main() -> None:
    line = compose_line()
    count = len(line)
    assert 1 <= count <= 160, f"line must be 1-160 chars, got {count}"

    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    print(f"{line} ({count} chars) -> {out_path}")


if __name__ == "__main__":
    main()
