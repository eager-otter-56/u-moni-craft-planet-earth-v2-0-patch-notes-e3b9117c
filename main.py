#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — v2 entry.

Writes the one-line patch note to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The line: a known issue every queue-joiner knows,
closed with the driest status tag in the changelog.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = (
    "Known issue: the queue you join becomes the slowest, and switching "
    "queues moves the slowdown with you. Status: working as intended."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 180 characters, not only white space, one line.
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1..180"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(text, encoding="utf-8")
    os.chmod(out_file, 0o644)

    # Readback: the file on disk must be the entry, byte for byte, mode 0644.
    written = out_file.read_text(encoding="utf-8")
    assert written == text, "written file does not match the entry"
    mode = stat.S_IMODE(os.stat(out_file).st_mode)
    assert mode == 0o644, f"unexpected file mode {oct(mode)}"
    return 0


if __name__ == "__main__":
    sys.exit(main())
