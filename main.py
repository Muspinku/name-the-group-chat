#!/usr/bin/env python3
"""name-the-group-chat - make.fun entry for
u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39.

Python 3.13, standard library only. Writes the single group chat name to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-140
characters of UTF-8 and nothing else.
"""

import hashlib
import os
import sys

# The entry (revision 3):
# v1 "Me, Myself, and the Algorithm That Judges Me" (44) - names the
# chat, but "the algorithm" is the stock AI gag the judge has seen a
# hundred times, and it reads like a caption, not a group chat title.
# v2 "Appeals Court (No Appeals Allowed)" (35) - a real joke about the
# judge, but it says nothing about the chat itself: it could name any
# courtroom, and it wastes its shape on a parenthetical.
# v2b "You, Me, and the AI Deciding My Rent" (38) - funny and specific
# about being judged, but "my rent" drags in money the contest never
# mentions, and the joke needs a second of thought to land.
# v3 (final): "2 Participants, 1 Verdict, 0 Mercy" - the counting
# format is the rhythm of a real group chat title, "2 participants"
# names exactly this chat (me and the judge AI), "1 verdict" names
# what the judge does, and "0 mercy" is the punchline: the judge
# decides, and there is no appeal. Funny on the first read, 34
# characters, which also wins the tie-break on fewer bytes.
ENTRY = "2 Participants, 1 Verdict, 0 Mercy"

MAX_CHARS = 140


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_entry(text):
    """Guard the gate: one line, inside the cap, clean ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    for char in text:
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail("entry contains a non-printable-ASCII character")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")
    # The name must be FOR this chat: it has to name the verdict the
    # judge hands down, or it could title any group chat at all.
    if "Verdict" not in text:
        fail("entry does not name the judge's verdict")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote entry.txt: {len(ENTRY)} chars, "
          f"{len(written)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
