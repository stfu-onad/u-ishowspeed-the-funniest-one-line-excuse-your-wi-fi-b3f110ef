#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one line, at most 200 characters, to /output/entry.txt:
the router's own excuse, in the router's voice.
"""

# The excuse, sharpened: the microwave is not interference, it is
# a love interest. Concrete router detail (2.4GHz, blinking back,
# 47 devices, firmware updates) with the twist up front: the
# router did not fail, it cheated.
LINE = (
    "Sorry, I dropped you to flirt with the neighbour's microwave "
    "- it hums at 2.4GHz, blinks back, and unlike your 47 devices, "
    "it never begs me for a firmware update."
)

import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
