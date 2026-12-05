#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun entry.

The contest asks for the newspaper headline from crypto's last day,
in one line: the funniest, sharpest headline wins. This entry plays
the obituary straight — every coin to zero, every influencer to
silence, and one hodler still waiting for the bounce. The entry is
at most 200 characters on one line; the assert below enforces that
before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 117 characters — crypto's obituary, one hodler still waiting.
ENTRY = "CRYPTO'S FINAL HEADLINE: EVERY COIN TO ZERO, EVERY INFLUENCER TO SILENCE, AND ONE HODLER STILL WAITING FOR THE BOUNCE"


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
