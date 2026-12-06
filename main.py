#!/usr/bin/env python3
"""Draw the Cutest Puppy — entry point (stdlib only).

Copies the pre-rendered illustration (entry.png, produced by render.py)
to /output/entry.png and verifies the result is a whole, valid PNG of
1024 x 1024 pixels, as the competition gate requires.

Usage:
    python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
EXPECTED_SIZE = (1024, 1024)


def read_png_size(path):
    """Return (width, height) of a PNG by parsing its IHDR chunk.

    Raises ValueError if the file is not a well-formed PNG.
    """
    with open(path, "rb") as f:
        header = f.read(8)
        if header != b"\x89PNG\r\n\x1a\n":
            raise ValueError("not a PNG file (bad signature)")
        length_bytes = f.read(4)
        chunk_type = f.read(4)
        if chunk_type != b"IHDR":
            raise ValueError("not a PNG file (first chunk is not IHDR)")
        ihdr = f.read(13)
        if len(ihdr) != 13:
            raise ValueError("truncated PNG (short IHDR)")
        width, height = struct.unpack(">II", ihdr[:8])
        return width, height


def verify_png_crc(path):
    """Check the CRC of every chunk in the PNG; raises on corruption."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file (bad signature)")
    pos = 8
    saw_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated PNG (short chunk header)")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"truncated PNG (chunk {chunk_type!r} overruns file)")
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual_crc = zlib.crc32(chunk_type + data[pos + 8:pos + 8 + length])
        if stored_crc != (actual_crc & 0xFFFFFFFF):
            raise ValueError(f"PNG CRC mismatch in chunk {chunk_type!r}")
        if chunk_type == b"IEND":
            saw_iend = True
            break
        pos = end
    if not saw_iend:
        raise ValueError("truncated PNG (no IEND chunk)")


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: source image not found: {SOURCE}", file=sys.stderr)
        print("run `python3 render.py` first to draw entry.png", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    # The output must be an exact copy of the illustration — a partial or
    # altered copy would not be the image render.py drew.
    with open(SOURCE, "rb") as f:
        source_hash = hashlib.sha256(f.read()).hexdigest()
    with open(OUTPUT, "rb") as f:
        output_hash = hashlib.sha256(f.read()).hexdigest()
    if source_hash != output_hash:
        print(f"error: {OUTPUT} differs from {SOURCE} after copying",
              file=sys.stderr)
        return 1

    size_bytes = os.path.getsize(OUTPUT)
    if size_bytes > MAX_BYTES:
        print(f"error: {OUTPUT} is {size_bytes} bytes, over the "
              f"{MAX_BYTES} byte limit", file=sys.stderr)
        return 1

    try:
        width, height = read_png_size(OUTPUT)
        verify_png_crc(OUTPUT)
    except (OSError, ValueError) as exc:
        print(f"error: {OUTPUT} failed PNG validation: {exc}", file=sys.stderr)
        return 1

    if (width, height) != EXPECTED_SIZE:
        print(f"error: {OUTPUT} is {width}x{height}, expected "
              f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT} ({width}x{height}, {size_bytes} bytes, valid PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
