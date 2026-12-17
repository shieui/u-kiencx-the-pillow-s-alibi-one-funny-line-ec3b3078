#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one short line to /output/entry.txt: the pillow, caught making
its owner late, pleads its case in a single sentence. The defence
leans on overtime the pillow never asked for -- it spent the night
flattened under somebody else's dreams, so the extra forty-five
minutes were unpaid labour, not a trap.
"""

import os

LINE = (
    "I've gone flat holding your dreams all night — I wasn't trapping "
    "you, I was collecting forty-five minutes of overtime."
)

MAX_CHARS = 160


def validate(text):
    """Gate: one non-empty line of at most 160 characters."""
    if not text or text.strip() != text:
        raise ValueError("entry must be one trimmed, non-empty line")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds the 160-character gate")
    return text


def output_path():
    """Entry path: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def write_entry(text, path=None):
    """Write the line so another user (the grader) can read it.

    Only the file created here is chmodded 0644; the output directory
    itself is never chmodded, because in the grader it is a root-owned
    mount point and chmod there would fail the whole run.
    """
    if path is None:
        path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text + "\n":
            raise ValueError("entry.txt read-back does not match the line")


def main():
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
