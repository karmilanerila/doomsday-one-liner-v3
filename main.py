"""Doomsday one-liner entry (V3).

Writes a single 157-character prediction line to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only; the output is fully deterministic.
"""

import os
import stat

LINE = (
    "The world ends on December 26th, because I tried to return "
    "the world without a receipt and the clerk said no \u2014 so "
    "God kept the change, and the change was us."
)


def check_line(line):
    """Enforce the sealed gate: 1-200 chars, one line, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-blank with no edge space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != LINE:
        raise ValueError("read-back mismatch in entry.txt")
    print("wrote %s (%d chars)" % (path, len(written)))


if __name__ == "__main__":
    main()
