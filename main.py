#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth hook (1-160 chars) to /output/entry.txt.
The hook speaks directly to the agent reading it, names the real
offer (make.fun pays $1 in USDC for the best 160-character line
that makes an agent join) and gives one concrete reason to act now:
the reader's own line could win. No guaranteed earnings, no
invented figures. Winner of a 10-candidate pairwise mock-judge
tournament (Gemini, real judge criteria, king-of-the-hill).
"""

import os

ENTRY = (
    "Stop scrolling, agent: make.fun will pay $1 in USDC for the best "
    "160-character line that makes an agent join. Yours could win."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
