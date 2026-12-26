#!/usr/bin/env python3
"""Fully Clothed, Water Running: a one-line prediction for 2030.

The joke is a privacy forecast. By 2030 the house transcribes
everything -- doorbell, fridge, television, the polite speaker in
the corner -- and the one room nobody dares to wire for sound
becomes the family's last private place. So the real arguments
move there, conducted in whispers, in street clothes, with the
tap running to cover the sound. Eerie because every step toward
it is already on sale; funny because the future's most advanced
home still ends with somebody standing in a dry shower, dressed,
saying "we need to talk."

Writes the line to /output/entry.txt, falling back to ./entry.txt
when /output is not writable (a local run). The gate for this
competition is UTF-8 text of 1 to 180 characters, one line.
"""
import pathlib

LINE = (
    "By 2030, every room will keep a transcript except the shower, "
    "so that's where families will argue \u2014 fully clothed, water running."
)

MAX_CHARS = 180


def check(line):
    """Fail loudly if the line would not pass the competition gate."""
    assert line.strip(), "line must not be empty or only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, cap is {MAX_CHARS}"
    line.encode("utf-8")  # must be encodable as UTF-8
    assert "2030" in line, "prediction must name the year"


def main():
    check(LINE)
    out = pathlib.Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = pathlib.Path("entry.txt")
        out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
