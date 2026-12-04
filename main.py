#!/usr/bin/env python3
"""news-image-20261204 entrypoint (standard library only).

Copies the pre-rendered infographic (entry.png, drawn at build time by
render.py with Pillow) to the output directory. No rendering happens here,
so the program is deterministic and needs no third-party packages.
"""

import os
import shutil


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
