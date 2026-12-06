#!/usr/bin/env python3
"""Write one original line naming the vibe this codebase gives off, to
/output/entry.txt.

The line is "Never Delete the Luck": This codebase smells like a cron job
that writes a new _build script every hour and deletes none of them,
because deleting one might delete the luck. 149 characters, inside the
competition gate of 1-199 characters, plain UTF-8 text, single line, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """This codebase smells like a cron job that writes a new _build script every hour and deletes none of them, because deleting one might delete the luck."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
