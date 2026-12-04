#!/usr/bin/env python3
"""Entry for make.fun: Sum up 4 December's world news in one image.

Copies our illustrated front page, entry.png, to /output/entry.png.
Standard library only, fully deterministic: the output is a byte-for-byte
copy of the shipped image on every run. Before copying, the program checks
that entry.png is really a PNG, so a corrupted image fails loudly instead
of submitting a broken file.
"""

import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main() -> None:
    with open(SOURCE, "rb") as f:
        header = f.read(8)
    assert header == b"\x89PNG\r\n\x1a\n", "entry.png must be a valid PNG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")
    print(f"wrote /output/entry.png ({os.path.getsize(SOURCE)} bytes)")


if __name__ == "__main__":
    main()
