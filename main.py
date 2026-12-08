# SPDX-License-Identifier: MIT
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. The line must be one sentence, 1-120 characters,
warm, specific and actionable today.
"""

import os

LINE = (
    "Tonight, wash one dish, fold one shirt, answer one message - "
    "small finished things are how a new life starts."
)


def validate(text):
    """Reject anything that is not exactly one short sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 120:
        raise ValueError("entry is %d characters, over the 120 limit" % len(text))
    endings = [c for c in text if c in ".!?"]
    if len(endings) != 1 or not text.rstrip().endswith(tuple(".!?")):
        raise ValueError("entry must be exactly one sentence ending in . ! or ?")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
