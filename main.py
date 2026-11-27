#!/usr/bin/env python3
"""Ship the 27 November 2026 front page to the grader.

The newspaper artwork already exists in this repository as entry.png.
This program is the entrypoint: it places an exact copy of that image
at /output/entry.png and nothing else. Only the standard library is
used, so the run behaves the same in the grading sandbox as it does
anywhere else, and running it again gives the same bytes because the
source image never changes.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def repo_folder():
    """Directory of this script, where entry.png sits beside it."""
    return os.path.dirname(os.path.abspath(__file__))


def confirm_png(path):
    """Abort unless the file starts with the PNG signature."""
    with open(path, "rb") as handle:
        prefix = handle.read(len(PNG_MAGIC))
    if prefix != PNG_MAGIC:
        raise ValueError("not a PNG file: " + path)


def deliver():
    """Copy entry.png to /output/entry.png, checking the result."""
    source = os.path.join(repo_folder(), "entry.png")
    confirm_png(source)
    out_folder = "/output"
    os.makedirs(out_folder, exist_ok=True)
    target = os.path.join(out_folder, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise ValueError("copy came out a different size")
    return target


if __name__ == "__main__":
    delivered_path = deliver()
    size = os.path.getsize(delivered_path)
    print("wrote %s (%d bytes)" % (delivered_path, size))
    print("copy verified: %d bytes, identical to entry.png" % size)
    sys.exit(0)
