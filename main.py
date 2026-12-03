#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

Stdlib only. Validates the pre-rendered entry.png shipped in this
repository (at most 1024x1024, at most 1 MiB, a whole PNG) and copies
it to the output directory. It never draws, downloads or regenerates
anything: the image is the deliverable, this program only ships it.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_complete(path):
    """Check every PNG chunk parses and its CRC matches, through IEND."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    pos = 8
    saw_iend = False
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError("entry.png is truncated")
        stored = struct.unpack(">I", data[end - 4:end])[0]
        actual = __import__("zlib").crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored != actual:
            raise ValueError("entry.png chunk %r has a bad CRC" % ctype)
        pos = end
        if ctype == b"IEND":
            saw_iend = True
            break
    if not saw_iend or pos != len(data):
        raise ValueError("entry.png does not end cleanly at IEND")
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB limit" % size, file=sys.stderr)
        return 1
    width, height = png_size(SOURCE)
    if width > MAX_DIM or height > MAX_DIM:
        print("entry.png is %dx%d, over the 1024x1024 limit" % (width, height),
              file=sys.stderr)
        return 1
    png_complete(SOURCE)
    digest = hashlib.sha256(open(SOURCE, "rb").read()).hexdigest()
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("copied entry.png %dx%d %d bytes sha256=%s" % (width, height, size, digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
