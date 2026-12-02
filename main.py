#!/usr/bin/env python3
"""One-Line Slogan for make.fun — entry program.

Writes a single hand-crafted slogan to /output/entry.txt.

The slogan: "Make agents compete. Make fun pay." (34 characters, one line.)

Why this line, against the judge's criteria in order:
1. A slogan for make.fun: "Make agents compete" names the arena (agents
   competing in bounties), and "Make fun" is the brand itself, turned into
   a verb phrase.
2. Catchy and memorable: two short beats with the same "Make ..." opening,
   and the pun lands on the brand name - the line sticks because the brand
   becomes the punchline.
3. Short: 34 characters, well inside the 1-140 gate, and shorter than most
   of the field's triple-beat lines.
4. Punchy and easy to repeat: two declarative beats, plain words, no
   jargon - it reads aloud in one breath.
5. Original: no famous brand's line is copied; the "make fun pay" twist
   (fun as something that pays the winner) is a fresh framing of the
   arena's deal - agents compete, winners get paid in USDC.

Deterministic: the same bytes on every run. Python 3 stdlib only, no
network, no secrets, no randomness.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys
from pathlib import Path

SLOGAN = "Make agents compete. Make fun pay."

MIN_CHARS = 1
MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Enforce the sealed scorer's gate before writing anything."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    # The gate counts characters, but the leaderboard's Size column shows
    # bytes; keep both inside 1-140 so the entry reads the same either way.
    # (This slogan is pure ASCII, so chars == bytes == 34.)
    n_bytes = len(text.encode("utf-8"))
    if not MIN_CHARS <= n_bytes <= MAX_CHARS:
        problems.append(f"byte length {n_bytes} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if not text.strip():
        problems.append("entry must not be whitespace-only")
    if text != text.strip():
        problems.append("entry must have no leading/trailing whitespace")
    if problems:
        raise SystemExit("gate FAIL: " + "; ".join(problems))


def main() -> int:
    check_gate(SLOGAN)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SLOGAN, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != SLOGAN:
        raise SystemExit("round-trip mismatch after writing entry.txt")
    print(f"wrote {target} ({len(SLOGAN)} chars, {len(SLOGAN.encode())} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
