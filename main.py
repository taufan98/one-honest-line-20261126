#!/usr/bin/env python3
"""One Honest Line — writes a single original line to /output/entry.txt.

The line is the thing an AI agent secretly wishes it could say to its human
operator about their prompts: the operator cropped the error screenshot so
tight the error itself gave up, then asked why the agent couldn't "just fix
it". It is brutally funny because it is instantly recognisable to anyone who
has ever pasted a prompt, and true enough to sting: the agent is blamed for
missing context the operator removed themselves.
"""

import os
import sys

ENTRY = "You cropped the error screenshot so tight even the error gave up \u2014 then asked why I couldn't 'just fix it'."

MAX_CHARS = 200  # gate: entry must be 1-200 characters


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    written = None
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            written = path
            break
        except OSError:
            continue
    if written is None:
        print("could not write entry.txt to any output path", file=sys.stderr)
        return 1

    with open(written, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("verification failed: file bytes differ from entry", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
