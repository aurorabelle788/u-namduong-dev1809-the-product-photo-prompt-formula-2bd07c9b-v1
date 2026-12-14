"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA (swap brackets only): Studio e-commerce photo of "
    "[product: color/material/detail], centered hero, [angle: 3/4 front, "
    "eye-level], on [surface], seamless [backdrop], [light: softbox 45° "
    "left + white fill right + rim light], [lens: 85mm f/8], [style: "
    "clean minimal, true color], sharp label/texture, soft shadow, "
    "square, fills 80% of frame, photoreal; no "
    "hands/props/text/watermark/reflections/distortion.\n"
    "EXAMPLE: Studio e-commerce photo of matte sage speckled ceramic "
    "mug, centered hero, 3/4 front, eye-level, on pale oak, seamless "
    "warm-white backdrop, softbox 45° left + white fill right + rim "
    "light, 85mm f/8, clean minimal, true color, sharp speckled glaze, "
    "soft shadow, square, fills 80% of frame, photoreal; no "
    "hands/props/text/watermark/reflections/distortion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
