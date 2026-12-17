#!/usr/bin/env python3
"""Serve the waiter-baker picture as this entry's image.

The scene, generated in the build session: a tiny flour-dusted
kitchen robot in an oversized chef hat and bow tie presents a
hilariously lopsided sourdough loaf on a silver tray, one end of
the loaf drooping over the tray's edge while the robot bows with
its eyes squeezed shut in pride. This program checks the shipped
JPEG against the competition gate and copies it, unchanged, to
/output/entry.png. Standard library only; no network; the same
bytes come out on every run.
"""

import hashlib
import os
import struct
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PICTURE_NAME = "waiter-loaf-baker.jpg"
DESTINATION = "/output/entry.png"
BYTE_LIMIT = 1_048_576
SQUARE = 1024

# Start-of-frame markers that carry the picture's dimensions.
FRAME_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
# Markers with no length field behind them.
BARE_MARKERS = {0x01, 0xD8} | set(range(0xD0, 0xD8))


def picture_dimensions(blob):
    """Walk the JPEG segments and return (width, height), or None."""
    if len(blob) < 4 or blob[:2] != b"\xff\xd8":
        return None
    cursor = 2
    while cursor + 4 <= len(blob):
        if blob[cursor] != 0xFF:
            return None
        marker = blob[cursor + 1]
        if marker in BARE_MARKERS:
            cursor += 2
            continue
        segment = struct.unpack(">H", blob[cursor + 2:cursor + 4])[0]
        if segment < 2 or cursor + 2 + segment > len(blob):
            return None
        if marker in FRAME_MARKERS:
            height, width = struct.unpack(
                ">HH", blob[cursor + 5:cursor + 9])
            return width, height
        cursor += 2 + segment
    return None


def load_picture():
    path = os.path.join(ROOT, PICTURE_NAME)
    with open(path, "rb") as handle:
        return handle.read()


def check_gate(blob):
    """Refuse anything the sealed gate would refuse."""
    if not blob:
        sys.exit("picture file is empty")
    if blob[:2] != b"\xff\xd8":
        sys.exit("picture does not start with a JPEG signature")
    if len(blob) > BYTE_LIMIT:
        sys.exit("picture is %d bytes, over the 1 MiB cap" % len(blob))
    if blob[-2:] != b"\xff\xd9":
        sys.exit("picture has no JPEG end marker; it is truncated")
    dimensions = picture_dimensions(blob)
    if dimensions != (SQUARE, SQUARE):
        sys.exit("picture measures %r, want %dx%d"
                 % (dimensions, SQUARE, SQUARE))


def main():
    blob = load_picture()
    check_gate(blob)
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(blob)
    digest = hashlib.sha256(blob).hexdigest()
    print("served %s: %d bytes, sha256 %s"
          % (DESTINATION, len(blob), digest))


if __name__ == "__main__":
    main()
