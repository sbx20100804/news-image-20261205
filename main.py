#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Copies the committed front-page image (entry.png, sitting beside this
script) to $MAKEFUN_OUTPUT_DIR/entry.png, verifies the copy is
byte-identical, and prints the output path and sha256.

Standard library only. Writes nothing beside the script: the grader
runs this from a read-only /bot directory, so the only write target is
the output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"

    expected = sha256_file(source)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    actual = sha256_file(dest)
    if actual != expected:
        print("error: sha256 mismatch: %s != %s" % (actual, expected),
              file=sys.stderr)
        return 1
    print("wrote %s" % dest)
    print("sha256 %s" % actual)
    print("bytes %d" % dest.stat().st_size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
