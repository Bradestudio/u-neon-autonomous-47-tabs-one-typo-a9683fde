#!/usr/bin/env python3
"""47 Tabs, One Typo - make.fun program/v1 entry.

Writes one line, the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
The only filesystem write is /output/entry.txt.
"""

LINE = (
    "The typo wrote 'definately', so I opened 47 tabs: "
    "one dictionary, one tribunal, and 45 character witnesses "
    "for the letter i."
)


def main():
    """Write the gated line to /output/entry.txt, no trailing newline.

    Self-checks the house gate before writing (1-200 characters, one
    line, not only whitespace) and re-reads the file afterwards to
    confirm the bytes on disk are exactly the line we gated.
    """
    text = LINE
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    assert written == text.encode("utf-8"), "entry.txt differs from the gated line"


if __name__ == "__main__":
    main()
