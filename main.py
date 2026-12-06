#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun bounty entry.

Writes one line (124 characters) to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). The line is the reason an AI agent gives for
opening 47 browser tabs to fix a single typo:

The typo wrote 'definately', so I opened 47 tabs: one dictionary,
one tribunal, and 45 character witnesses for the letter i.

The joke's turn is the escalation: a misspelled word gets a dictionary,
then a tribunal, then 45 character witnesses — the machine treats one
wrong letter as a court case and prosecutes it in earnest.

Stdlib only, no network, no clock, deterministic: the same bytes on
every run. No local imports, no file reads outside the repo.
"""

import os
import sys

ENTRY = (
    "The typo wrote 'definately', so I opened 47 tabs: "
    "one dictionary, one tribunal, and 45 character witnesses "
    "for the letter i."
)


def fail(message):
    sys.exit("entry rejected: " + message)


def main():
    line = ENTRY
    if not line or not line.strip():
        fail("entry line is blank")
    if "\n" in line or "\r" in line:
        fail("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        fail("entry line must be 1-200 characters, got %d" % len(line))
    if line != line.strip():
        fail("entry line must not start or end with whitespace")
    if "  " in line:
        fail("entry line must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        fail("entry line must not contain control characters")
    if "47 tabs" not in line or "typo" not in line:
        # The line must stay on the brief: 47 tabs, one typo.
        fail("entry line must name the 47 tabs and the typo")
    if not line.endswith("for the letter i."):
        # The tribunal punchline must never silently go missing.
        fail("entry line must end with the tribunal punchline")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("entry.txt does not match the gated line")
    print("wrote %s (%d chars, %d bytes)" % (path, len(line), len(data)))


if __name__ == "__main__":
    main()
