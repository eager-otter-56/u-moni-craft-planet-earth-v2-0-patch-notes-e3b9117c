"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single patch-note line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The entry is one line of text, 1-180 characters,
written as a genuine changelog entry for Planet Earth v2.0.
"""

import os

ENTRY = "Fixed: the moon now sets on schedule; the tides' three complaints about the new hours were closed as wontfix and escalated to the sun."


def main():
    # Gate: one line of UTF-8 text, 1-180 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert ENTRY.strip() and "\n" not in ENTRY, "entry must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Readback check: what was written is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"


if __name__ == "__main__":
    main()
