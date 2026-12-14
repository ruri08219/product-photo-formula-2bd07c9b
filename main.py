#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry.

Writes the chosen formula to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 780 characters, and the
brief requires the whole entry under 120 words, so both are validated
before anything is written, and the file is read back after writing.
"""
import os
import sys

ENTRY = (
    'FORMULA: "[PRODUCT+size/material], [ANGLE: 45\u00b0 three-quarter/'
    "straight-on hero/top-down], on [SURFACE: white acrylic/warm oak], "
    "[BACKGROUND: seamless white/warm beige linen], [LIGHTING: 5500K "
    "softbox 45\u00b0 upper-left + fill card], [LENS: 85mm f/8 deep focus], "
    "[STYLE: clean catalog/soft lifestyle], soft natural shadow, "
    "true-to-life color no cast, label fully readable no glare, "
    "[SCALE: coin/ruler beside], 8K sharp, no hands/clutter/watermark/"
    'extra props." EXAMPLE: "250ml amber glass honey jar, 45\u00b0 '
    "three-quarter, on warm oak, warm beige linen, 5500K softbox 45\u00b0 "
    "upper-left + fill card, 85mm f/8 deep focus, clean catalog, soft "
    "shadow, true-to-life color no cast, label fully readable no glare, "
    "coin beside for scale, 8K sharp, no hands/clutter/watermark/props.\""
)

MIN_CHARS = 1
MAX_CHARS = 780
MAX_WORDS = 120


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    if len(text.split()) >= MAX_WORDS:
        sys.exit("entry must be under %d words, got %d" % (MAX_WORDS, len(text.split())))
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        sys.exit("entry must not be only whitespace")
    # The brief needs both halves: a fill-in formula and a filled example.
    for marker in ("FORMULA:", "EXAMPLE:", "[ANGLE:", "[LIGHTING:", "[LENS:"):
        if marker not in text:
            sys.exit("entry is missing required marker %s" % marker)


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            sys.exit("read-back mismatch: entry.txt does not hold the entry")


if __name__ == "__main__":
    main()
