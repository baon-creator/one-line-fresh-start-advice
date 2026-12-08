"""One-line advice for a fresh start.

Writes a single warm, actionable line of advice to /output/entry.txt.
Pure standard library, deterministic: the same bytes on every run.
"""

import os

ENTRY = "Pack one box, make one call, take one walk \u2014 a fresh start is built from finished small things."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Gate: entry must be 1-120 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 120, "entry length out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Keep the file world-readable like a normal text artifact.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
