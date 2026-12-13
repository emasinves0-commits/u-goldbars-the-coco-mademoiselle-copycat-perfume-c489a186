#!/usr/bin/env python3
"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic: the entry is a fixed string; the program only validates
it (1-800 characters, not whitespace-only, UTF-8) and writes it with
no trailing newline.
"""
import os

ENTRY = """Mademoiselle, Upside Down — a 10ml spray you can wear tonight
You need: a 10ml spray bottle, perfumer's alcohol (or 190-proof vodka), and craft-shop fragrance/essential oils below. Build base-first, so citrus goes in last and stays bright.
1. Base: 4 drops patchouli, 2 vetiver, 4 vanilla, 5 white musk.
2. Heart: 7 drops May rose, 4 jasmine, 3 lychee.
3. Top: 6 drops Sicilian orange, 5 bergamot. (40 drops ≈ 2ml, a 20% blend.)
4. Fill to the shoulder with alcohol (about 8ml), cap, shake 30 seconds, rest 2 hours — no weeks of waiting.
5. Patch-test first; keep away from flame, never wear oils undiluted.
On skin: first 10 minutes orange-bergamot sparkle, then rose, jasmine and lychee, settling into patchouli, vetiver, vanilla and white musk. Too sharp? +2 drops vanilla. Too sweet? +2 bergamot."""

def main():
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is whitespace only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
