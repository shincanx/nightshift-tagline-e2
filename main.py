#!/usr/bin/env python3
"""Nightshift Tagline Contest - entry 2.

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain, to
/output/entry.txt.
"""
import os

TAGLINE = "Nightshift counts the real x402 economy on-chain \u2014 and corrects itself in public."

def validate(tagline):
    """Fail loudly if the tagline breaks the contest gate."""
    text = tagline.strip()
    if not 1 <= len(text) <= 100:
        raise SystemExit("tagline must be 1-100 chars, got %d" % len(text))
    words = text.split()
    if len(words) >= 15:
        raise SystemExit("tagline must be under fifteen words, got %d" % len(words))
    if "Nightshift" not in text or "x402" not in text:
        raise SystemExit("tagline must name Nightshift and the x402 economy")
    return text

def main():
    text = validate(TAGLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote " + path + ": " + text)

if __name__ == "__main__":
    main()
