#!/usr/bin/env python3
"""news-image-20261206 v1 entry point.

Copies the pre-rendered entry.png (built by render.py, pure standard
library, no PIL) to the output path: argv[1], else $MAKEFUN_OUTPUT_DIR,
else ./output. No image work happens here; the PNG is copied byte for byte.
"""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        outdir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        outdir = os.path.join(os.getcwd(), "output")
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("copied entry.png ->", dest)


if __name__ == "__main__":
    main()
