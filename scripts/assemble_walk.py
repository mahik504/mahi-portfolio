#!/usr/bin/env python3
"""
Assemble sequential transparent PNG walk frames into an 800x600 animated WebP
(and optional GIF fallback) for the fixed sidebar loop.

Run with project venv:
  .venv\\Scripts\\python.exe scripts/assemble_walk.py --input-dir portfolio-inputs/illustrations/sidebar-walk --out-webp public/assets/character/explorer-walking.webp
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from PIL import Image


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble walk-cycle PNG frames into animated WebP + GIF.")
    parser.add_argument("--input-dir", required=True, type=Path, help="Folder of ordered walk frame PNGs.")
    parser.add_argument("--out-webp", required=True, type=Path, help="Output animated WebP path.")
    parser.add_argument("--out-gif", type=Path, default=None, help="Optional fallback GIF path.")
    parser.add_argument("--fps", type=float, default=8.5, help="Frames per second (default: 8.5).")
    parser.add_argument("--width", type=int, default=800, help="Canvas width (default: 800).")
    parser.add_argument("--height", type=int, default=600, help="Canvas height (default: 600).")
    args = parser.parse_args()

    frame_paths = sorted(p for p in args.input_dir.glob("*.png"))
    if len(frame_paths) < 2:
        print(f"Need at least 2 PNG frames in {args.input_dir}, found {len(frame_paths)}.", file=sys.stderr)
        return 2

    duration_ms = max(40, int(round(1000.0 / args.fps)))
    frames: list[Image.Image] = []
    for p in frame_paths:
        im = Image.open(p).convert("RGBA")
        im.thumbnail((args.width, args.height), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", (args.width, args.height), (0, 0, 0, 0))
        x = (args.width - im.width) // 2
        y = args.height - im.height  # bottom-align feet baseline
        canvas.paste(im, (x, y), im)
        frames.append(canvas)

    args.out_webp.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        args.out_webp,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
        lossless=True,
        background=(0, 0, 0, 0),
    )
    print(f"Wrote animated WebP: {args.out_webp} ({len(frames)} frames @ {args.fps} fps)")

    if args.out_gif:
        args.out_gif.parent.mkdir(parents=True, exist_ok=True)
        frames[0].save(
            args.out_gif,
            format="GIF",
            save_all=True,
            append_images=frames[1:],
            duration=duration_ms,
            loop=0,
            disposal=2,
            transparency=0,
        )
        print(f"Wrote fallback GIF: {args.out_gif}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
