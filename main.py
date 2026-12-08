#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Tomorrow's BTC call: two sentences (283 characters) naming the
direction and target, the single key catalyst, and an exact
invalidation level. Writes the call to /output/entry.txt.

Python 3.13, standard library only. No network, no randomness,
no clock, no environment dependence: the output is a constant,
so two runs are byte-identical by construction.
"""

import os
import sys

ENTRY = "Tomorrow BTC falls to $44,500: with a 25bp Fed hike 99% priced into the 2:00 PM ET decision, there is no dovish surprise left to buy and every hawkish word to sell, while BTC's 19% bounce off $40,864 is already fading from $48,764. The call is dead if BTC's daily close tops $48,800."

GATE_MIN = 1
GATE_MAX = 400


def main() -> int:
    text = ENTRY
    # Gate self-check: UTF-8, 1-400 characters, not only whitespace,
    # one or two sentences, no surrounding whitespace.
    assert isinstance(text, str)
    assert GATE_MIN <= len(text) <= GATE_MAX, f"length {len(text)} outside 1-400"
    assert text.strip() == text, "surrounding whitespace"
    assert 1 <= text.count(".") <= 2, "must be one or two sentences"
    text.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back what was written and confirm it is exactly the gated
    # text: a partial or recoded write in the sandbox must fail loudly
    # here instead of silently reaching the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the gated text"
    assert len(written.encode("utf-8")) == len(text.encode("utf-8"))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
