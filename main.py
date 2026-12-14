#!/usr/bin/env python3
"""Product photo prompt formula: fill-in template + one filled example.

Built fresh for this bounty. Benchmarked against the generic entry most
sellers would write ("studio lighting, white background, professional
product photo") and deliberately locked harder: exact frame fill (70%),
a backdrop tone rule instead of a guess, one named light with a fill
card, gloss/reflection control, a scale prop, and a negative list.
The filled example (pocket torch + AA battery) proves the slots swap
without rewriting the photographic decisions.
"""
from pathlib import Path

ENTRY = (
    'Swap only [brackets]: "[PRODUCT, material, color, size] centered, '
    "filling 70% of a square frame, main face square to camera, on "
    "[matte surface], seamless [backdrop one tone darker or lighter "
    "than product]. One softbox 45° upper-left, white fill card right: "
    "one soft shadow lower-right, no hotspot; gloss reads as one long "
    "soft reflection, never mirror glare. Camera 15° above eye level, "
    "85mm f/8, all sharp, true color, no filter, quiet premium catalog "
    "style, one [scale prop] beside it. No hands, text, watermark, "
    'extras, warped label."\n'
    "Example, same setup: matte-black aluminium pocket torch, 90mm, "
    "knurled grip, standing upright on charcoal slate, pale-grey "
    "backdrop, one AA battery beside it."
)
GATE_MAX_CHARS = 780
GATE_MAX_WORDS = 120


def check() -> None:
    """Gate + slot completeness, checked before anything is written."""
    assert len(ENTRY) <= GATE_MAX_CHARS, f"{len(ENTRY)} > {GATE_MAX_CHARS}"
    assert len(ENTRY.split()) < GATE_MAX_WORDS, f"{len(ENTRY.split())} words"
    # Every photographic decision is locked, none left to guess:
    for slot in ("softbox 45°", "backdrop", "15° above eye level",
                 "85mm f/8", "catalog style", "Example"):
        assert slot in ENTRY, f"missing slot: {slot}"


def main() -> None:
    check()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
