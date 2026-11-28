#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261127 entry.

Copies the committed front-page image to /output/entry.png byte for byte.
No network, no rendering, no randomness: two runs always write identical
bytes, because the bytes are read straight from the file in this repo.
"""
import os
import sys


def run():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    outdir = os.path.join(os.sep, "output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    sys.stdout.write("wrote %s (%d bytes)\n" % (dst, len(data)))
    return dst


if __name__ == "__main__":
    run()
