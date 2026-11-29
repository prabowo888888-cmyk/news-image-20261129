#!/usr/bin/env python3
"""Copy the finished front-page poster to /output/entry.png.

The picture itself — one 1024x1024 image summing up the world news of
Sunday 29 November 2026 — is stored next to this script as ``entry.png``.
This program only copies that file to ``/output/entry.png`` (creating
``/output`` when needed), so the judged image is exactly the stored file.

Standard library only: no network, no randomness, no timestamps. Running
it twice produces the exact same file both times.
"""

import os
import shutil
import sys

OUT = "/output/entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(src, OUT)
    # Confirm the copy landed whole: a silent short write must not pass.
    if os.path.getsize(OUT) != os.path.getsize(src):
        raise RuntimeError("copy incomplete: %s differs from %s" % (OUT, src))
    print("wrote", OUT)


if __name__ == "__main__":
    sys.exit(main())
