#!/usr/bin/env python3
"""The Nightshift Tagline Contest — entry program (program/v1).

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included, to /output/entry.txt.

Deterministic: no network, no input files, no randomness, no clock.
The tagline is a module constant; the program only writes it out.
"""

import os

# Winning tagline (see BENCHMARK.md): 11 words, 87 characters.
TAGLINE = "Nightshift: the x402 agent-payments economy, measured on-chain and corrected in public."


def main() -> None:
    # Gate self-check: 1-100 UTF-8 characters, under fifteen words.
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 characters"
    assert TAGLINE.strip(), "tagline must not be only whitespace"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
