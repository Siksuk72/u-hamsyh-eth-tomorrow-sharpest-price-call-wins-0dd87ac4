#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes one sharp ETH price call for the next trading day
(1-2 sentences, 1-240 characters) to /output/entry.txt.
"""

import os

# Parent pass: entrypoint re-verified locally; entry text kept byte-exact.

ENTRY = (
    "ETH falls to $1,380 tomorrow as the 13% weekly slide breaks the "
    "$1,407 24-hour low; invalidated if ETH trades above $1,450."
)

MAX_CHARS = 240


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, outside the 1-{MAX_CHARS} gate"
    )
    text.encode("utf-8").decode("utf-8")  # UTF-8 round-trip
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
