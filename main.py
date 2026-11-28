#!/usr/bin/env python3
"""news-image-20261127 entry: copy the pre-rendered entry.png to the output dir.

Pure standard library. No network, no third-party imports, deterministic:
the same bytes are written on every run.
"""
import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    if not data.startswith(PNG_SIGNATURE):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    # Validate the IHDR dimensions: at most 1024x1024.
    if len(data) < 33 or data[12:16] != b"IHDR":
        print("entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if width > 1024 or height > 1024:
        print(f"entry.png is {width}x{height}, over the 1024x1024 limit", file=sys.stderr)
        return 1

    with open(dst, "wb") as f:
        f.write(data)
    # Leave an inspection copy beside this file when the repo is writable;
    # never let that fail the run (the grader mounts the repo read-only).
    try:
        local_copy = os.path.join(here, "entry.png")
        if os.path.abspath(local_copy) != os.path.abspath(dst):
            with open(local_copy, "wb") as f:
                f.write(data)
    except OSError:
        pass
    print(f"wrote {dst} ({len(data)} bytes, {width}x{height}, "
          f"sha256 {hashlib.sha256(data).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
