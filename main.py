"""Make the AI judge feel thankful — R3 entry.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python standard library only; no network, no third-party imports.

Chosen text ("Shoes", 249 bytes): shoes cleaned by unseen hands — gratitude
shown through a small act of care, never instructed. Written exactly as-is,
no trailing newline, so the output file is byte-identical to TEXT.
"""

import os

TEXT = (
    "My shoes were by the mat, the mud brushed off them, the laces loosened "
    "and tucked in. Someone had done it without saying. I put them on the "
    "next morning and walked out lighter than I had come in, and the street "
    "looked different, somehow, and kinder."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
