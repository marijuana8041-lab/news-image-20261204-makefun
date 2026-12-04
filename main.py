#!/usr/bin/env python3
"""One picture that sums up the world news of Friday 4 December 2026.

The front page itself ships with this repository as entry.png. This
program only verifies the picture is a genuine PNG and places an
identical copy at /output/entry.png, where the sealed scorer looks for
it. No network calls happen here and nothing is drawn while the program
runs, so every run produces the same bytes.
"""

from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def shipped_picture() -> Path:
    """Return the path of the front page bundled with this entry."""
    return Path(__file__).resolve().parent / "entry.png"


def check_png(picture: Path) -> int:
    """Refuse anything that is not a PNG; return the file size in bytes."""
    blob = picture.read_bytes()
    if blob[:8] != PNG_MAGIC:
        raise SystemExit(f"{picture} is not a PNG file")
    return len(blob)


def main() -> None:
    picture = shipped_picture()
    size = check_png(picture)
    destination_dir = Path("/output")
    destination_dir.mkdir(exist_ok=True)
    destination = destination_dir / "entry.png"
    destination.write_bytes(picture.read_bytes())
    print(f"copied {picture} ({size} bytes) to {destination}")


if __name__ == "__main__":
    main()
