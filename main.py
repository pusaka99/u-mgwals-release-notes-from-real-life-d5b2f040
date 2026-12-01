#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one changelog line (at most 160 characters) for an everyday habit
to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes on every run.
"""
import os
import sys

LINE = (
    "Bug #1042: 'I'll do it tomorrow' auto-renews daily since 2019; "
    "fix scheduled for tomorrow."
)

# The gate the sealed scorer enforces: 1 to 160 characters, one line.
MAX_CHARS = 160


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= MAX_CHARS:
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(data)}",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != text.strip() or len(text) != len(LINE):
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
