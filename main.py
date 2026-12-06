#!/usr/bin/env python3
"""news-image-20261206 entrypoint (Python 3.13, standard library only).

The poster is rendered by draw_poster.py and shipped in this repository
as entry.png; this program copies it to the grader's output directory.
Two runs write the same bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    sys.stderr.write("copied entry.png to %s\n" % dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
