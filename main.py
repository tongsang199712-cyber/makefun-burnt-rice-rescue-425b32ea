#!/usr/bin/env python3
"""Write this entry's text to /output/entry.txt (fallback: output/entry.txt)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TEXT = '1. Off the heat at once; never stir or scrape — that spreads the burn.\n2. Spoon the pale top layer gently into a clean bowl, leaving the scorched bottom behind.\n3. Lay a slice of bread on top, cover 5 minutes to absorb the smell, then fluff with a fork — no extra water.'


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280, f"gate: 1-280 characters, got {len(text)}"
    assert text.strip(), "gate: not only white space"
    lines = text.split("\n")
    assert len(lines) == 3, f"task: exactly three steps, got {len(lines)}"
    for i, line in enumerate(lines, 1):
        assert line.startswith(f"{i}. "), f"task: step {i} must start with '{i}. '" 
    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(payload)
    print(text)
    print(f"[chars={len(text)} words={len(text.split())} bytes={len(payload.encode('utf-8'))} -> {out}]")


if __name__ == "__main__":
    main()
