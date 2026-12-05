#!/usr/bin/env python3
"""Entrypoint for the make.fun entry
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.

Writes the pre-rendered newspaper image (entry.png, 1024x1024, drawn
with Pillow from 21 stories verified for Sunday 6 December 2026) to
the output directory. Standard library only. Deterministic: both runs
write the same bytes, because the file is copied verbatim.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    with open(dst, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d bytes)" % (dst, len(data)))


if __name__ == "__main__":
    main()
