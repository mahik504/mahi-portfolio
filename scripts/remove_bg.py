#!/usr/bin/env python3
"""
Local open-source background removal via rembg (danielgatis/rembg).
Intended for isolating character layers, ticket hands, or companion sketches
into transparent RGBA PNGs without altering foreground strokes.

Run with project venv:
  .venv\\Scripts\\python.exe scripts/remove_bg.py --input raw.png --output out.png
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from PIL import Image
from rembg import remove


def main() -> int:
    parser = argparse.ArgumentParser(description="Remove background into transparent RGBA PNG via rembg.")
    parser.add_argument("--input", required=True, type=Path, help="Source image path.")
    parser.add_argument("--output", required=True, type=Path, help="Transparent PNG output path.")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Input not found: {args.input}", file=sys.stderr)
        return 2

    src = Image.open(args.input).convert("RGBA")
    out = remove(src)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    out.save(args.output, format="PNG", optimize=True)
    print(f"Wrote transparent PNG: {args.output} ({out.width}x{out.height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
