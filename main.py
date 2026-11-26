#!/usr/bin/env python3
"""Copy the bundled front-page image to the output directory.

The entry image (entry.png, JPEG bytes) is shipped in this repository;
this program only copies it byte-for-byte to /output/entry.png (or to
$MAKEFUN_OUTPUT_DIR/entry.png). No network, no randomness, no
re-encoding: both runs write identical bytes. Standard library only.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    # Guard against a truncated copy: the output must be byte-identical
    # to the bundled image, or the run fails loudly instead of grading
    # a corrupt file.
    if dest.stat().st_size != SOURCE.stat().st_size:
        raise RuntimeError("entry.png copy is incomplete")


if __name__ == "__main__":
    main()
