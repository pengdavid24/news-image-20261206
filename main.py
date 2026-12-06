#!/usr/bin/env python3
"""Reproduce the news-image entry for 6 December 2026.

The entry artwork is stored in this repository as ``entry.png``. Running
this script copies that file, unchanged, to the output directory so the
judging harness can display exactly the image that was submitted. No
network access is used and the result is byte-for-byte identical on every
run.
"""

import hashlib
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = Path("/output")


def digest(path: Path) -> str:
    """Return the SHA-256 hex digest of the file at *path*."""
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def find_source() -> Path:
    """Return the path of the entry image sitting next to this script."""
    here = Path(__file__).resolve().parent
    candidate = here / IMAGE_NAME
    if not candidate.is_file():
        raise FileNotFoundError(f"entry image not found: {candidate}")
    return candidate


def reproduce(destination_dir: Path) -> Path:
    """Copy the entry image into *destination_dir* and return its path.

    After copying, the destination is hashed and compared with the source
    so a partial or corrupted write is caught immediately instead of
    being handed to the judge as a broken image.
    """
    source = find_source()
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / IMAGE_NAME
    shutil.copyfile(source, target)
    if digest(target) != digest(source):
        target.unlink(missing_ok=True)
        raise IOError(f"copy verification failed for {target}")
    return target


def main(argv: list[str]) -> int:
    out_dir = Path(argv[0]) if argv else DEFAULT_OUTPUT_DIR
    produced = reproduce(out_dir)
    print(f"Wrote {produced} ({produced.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
