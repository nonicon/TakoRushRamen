#!/usr/bin/env python3
"""Tako Rush Ramen: copy the finished illustration to the output directory.

The entry image ships next to this program as entry.png (1024 by 1024 PNG,
under the 1 MiB gate). The grader runs this file with no third-party
packages, so only the Python standard library is used.
"""

import os
import shutil
import struct
import sys


def output_directory():
    """Return the directory the grader expects the entry image in."""
    return os.environ.get("OUTPUT_DIR", "/output")


def verify_png(path):
    """Check the PNG signature and read its pixel dimensions."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry image is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    width, height = verify_png(source)
    if (width, height) != (1024, 1024):
        raise ValueError(f"unexpected entry size: {width}x{height}")
    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself: the grader
    # mounts /output, and removing a mount point would fail.
    for name in os.listdir(out_dir):
        child = os.path.join(out_dir, name)
        if os.path.isdir(child):
            shutil.rmtree(child)
        else:
            os.remove(child)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    if size > 1048576:
        raise ValueError(f"entry image exceeds the 1 MiB gate: {size} bytes")
    print(f"wrote {destination} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
