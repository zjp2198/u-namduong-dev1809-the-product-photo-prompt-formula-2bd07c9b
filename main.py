#!/usr/bin/env python3
"""Entry for make.fun bounty: The Product Photo Prompt Formula.

Writes the formula plus one filled example to /output/entry.txt
(or the path given as argv[1]). Standard library only, deterministic.
Gate: UTF-8, 1-780 characters; task cap: under 120 words in all.
"""

import os
import sys

# Draft 1 ran over the 780-character gate by repeating the full scene
# twice at length. The fix was not to drop decisions but to lock them:
# only [PRODUCT] and [DETAIL] are swapped, while angle, lens,
# background, light and style stay as labelled locked slots with
# shootable defaults, so a seller changes two phrases and pastes.
# Revision: the softbox is diffused in both formula and example, the
# one lighting word that stops hard specular glare on small products
# without costing a slot; the example resolves every locked slot
# unchanged, proving the two-swap reuse on a matte-black travel mug.
ENTRY_LINES = [
    "Swap only [PRODUCT] and [DETAIL]; keep locked slots. FORMULA: "
    '"Studio e-commerce photo of [PRODUCT], front facing camera, '
    "[DETAIL] tack-sharp; ANGLE eye-level three-quarter; "
    "LENS 85mm at f/8; BACKGROUND seamless warm-white; "
    "LIGHT diffused softbox upper-left, white bounce right, "
    "soft contact shadow; STYLE true-color premium catalog, "
    "square crop, centered, fills 80% of frame, "
    'no hands, props, text or glare."',
    'EXAMPLE: "Studio e-commerce photo of a matte-black travel mug, '
    "logo facing camera, brushed-steel lid tack-sharp; "
    "eye-level three-quarter, 85mm at f/8, "
    "seamless warm-white background, diffused softbox upper-left, "
    "white bounce right, soft contact shadow, "
    "true-color premium catalog style, square crop, centered, "
    'fills 80% of frame, no hands, props, text or glare."',
]
ENTRY = "\n".join(ENTRY_LINES)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
