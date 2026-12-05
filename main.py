#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory (stdlib only)."""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    shutil.copyfile(src, dst)

if __name__ == "__main__":
    main()
