#!/usr/bin/env python3
"""Copy the entry image to the output directory and verify the copy.

The entry image is pre-rendered and stored in this repository as
entry.png; this program only copies it, so two runs write identical bytes.
No network is used.
"""
import hashlib
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    src_hash = sha256(SOURCE)
    dst_hash = sha256(dest)
    if src_hash != dst_hash:
        print(f"hash mismatch: {src_hash} != {dst_hash}", file=sys.stderr)
        return 1
    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes, sha256 {dst_hash})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
