#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line (1-200 characters) describing the cat to
/output/entry.txt. Fully deterministic: no input, no randomness, no
network, no clock — every run produces the same bytes.
"""

import os

LINE = (
    "Every night at 4 a.m., my orange tabby Mochi stages a sit-in on my "
    "chest to protest a full food bowl, then knocks my glasses off the "
    "nightstand like a tiny landlord collecting rent."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"line must be 1-200 chars, got {len(text)}")
    if "\n" in text or text != text.strip():
        raise SystemExit("line must be a single line with no surrounding space")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
