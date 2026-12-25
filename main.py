#!/usr/bin/env python3
"""Last words of a smartphone at 1% battery. Writes one line to entry.txt."""

import os

line = "I turned yellow and begged at ten percent; you spent it all refreshing rain while standing in it—dead fully informed, from inside the rain."


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
