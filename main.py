#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example
(a studio-quality e-commerce product photo prompt) to /output/entry.txt.
Gate: UTF-8 text, 1-780 characters; task: under 120 words total.
Stdlib only; no imports beyond os.
"""

import os

ENTRY = """FORMULA - swap the [brackets]:
Studio photo of [PRODUCT: material, colour, finish] on [SURFACE] against [BACKGROUND]. Light: [KEY] from [SIDE], [RIM] from behind, soft shadow below. Camera: [ANGLE], [LENS] at f/[APERTURE], focus on [DETAIL]. Style: [STYLE], [PALETTE] palette, [SPACE] empty for text. Keep shape, label, colours exact; no added text or watermark.

EXAMPLE - serum bottle:
Studio photo of an amber glass serum bottle, black dropper cap, on a travertine slab against cream backdrop. Light: large softbox key from upper left, rim from behind, soft shadow below. Camera: eye-level three-quarter, 85mm at f/8, focus on the label. Style: clean commercial, warm palette, top third empty for text. Keep shape, label, colours exact; no added text or watermark.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    # Gate self-check: 1-780 chars, under 120 words.
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
