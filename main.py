#!/usr/bin/env python3
"""Today's News in One Image: Sunday 6 December 2026.

This program writes the finished newspaper front page to the output
folder. The page is "THE SUNDAY LEDGER" for Sunday 6 December 2026:
one lead story (Bitcoin plunging below $41,000, with a red 24h chart)
and three smaller stories (Ethereum sinking 15% in a day, fear
gripping the market, India naming its T20 World Cup squad). Every
story names its source and the date 6 December 2026, so a reader can
check each one. The page itself ships in the repository as entry.jpg;
this program copies its exact bytes to /output/entry.png (falling back
to ./output) and then verifies the written file: it must be a whole
JPEG, at most 1 MiB, 1024 by 1024 pixels, and byte-identical to the
shipped page. No network, no extra files, no dotfiles in the output
folder — just the one page.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def pick_output():
    """Return the output folder: /output when it exists, else ./output."""
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def jpeg_dimensions(data):
    """Parse width and height from a JPEG's SOF marker (stdlib only)."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: bad SOI marker")
    i = 2
    while i + 1 < len(data):
        if data[i] != 0xFF:
            raise ValueError("not a JPEG: bad marker prefix")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("not a JPEG: no SOF marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source_path):
        raise ValueError("missing entry.jpg next to main.py: %s" % source_path)
    with open(source_path, "rb") as f:
        data = f.read()
    if not data:
        raise ValueError("entry.jpg is empty")

    if len(data) > MAX_BYTES:
        raise ValueError(
            "entry.jpg is %d bytes, over the 1 MiB gate" % len(data)
        )
    if data[0:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG")
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.jpg is %dx%d, expected 1024x1024" % (width, height)
        )

    out_dir = pick_output()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)

    # Verify what was actually written, not just what was read.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("written entry.png differs from entry.jpg")
    width, height = jpeg_dimensions(written)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "written entry.png is %dx%d, expected 1024x1024"
            % (width, height)
        )
    if len(written) > MAX_BYTES:
        raise ValueError("written entry.png is over the 1 MiB gate")

    # The output folder must hold only the entry itself.
    leftovers = sorted(os.listdir(out_dir))
    if leftovers != ["entry.png"]:
        raise ValueError(
            "unexpected files in output folder: %s" % ", ".join(leftovers)
        )

    print(
        "wrote %s (%d bytes, %dx%d, byte-identical to entry.jpg, sha256 %s)"
        % (
            out_path,
            len(written),
            width,
            height,
            hashlib.sha256(written).hexdigest(),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
