#!/usr/bin/env python3
"""
Convert clean monochrome black-on-white line-art scans/drawings into
exact single-ink (#810036 or custom hex) RGBA transparent PNGs.

IMPORTANT:
- Use ONLY on monochrome ink line art on white paper/background.
- Do NOT run on portraits, photographs, screenshots, full-color paintings,
  or shaded illustrations unless inspecting a preview.
- Always keeps the source file untouched and writes a new RGBA PNG.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import numpy as np
from PIL import Image


def parse_hex(value: str) -> tuple[int, int, int]:
    value = value.strip().lstrip("#")
    if len(value) != 6:
        raise argparse.ArgumentTypeError("Ink colour must be a 6-digit hex code, e.g. #810036.")
    try:
        return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Ink colour contains non-hex characters.") from exc


def convert_image(input_path: Path, output_path: Path, ink: tuple[int, int, int], threshold: int, gamma: float) -> tuple[int, int]:
    image = Image.open(input_path).convert("RGBA")
    rgba = np.asarray(image, dtype=np.uint8)
    rgb = rgba[..., :3].astype(np.float32)
    source_alpha = rgba[..., 3].astype(np.float32) / 255.0

    gray = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    darkness = np.clip((threshold - gray) / threshold, 0.0, 1.0)
    alpha = np.power(darkness, gamma) * source_alpha

    out = np.zeros((rgba.shape[0], rgba.shape[1], 4), dtype=np.uint8)
    out[..., 0] = ink[0]
    out[..., 1] = ink[1]
    out[..., 2] = ink[2]
    out[..., 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, mode="RGBA").save(output_path, format="PNG", optimize=True)
    return image.width, image.height


def main() -> int:
    parser = argparse.ArgumentParser(description="Tint white-background monochrome line art to a single ink colour.")
    parser.add_argument("--input", required=True, type=Path, help="Source image or folder of PNG/JPG files.")
    parser.add_argument("--output", required=True, type=Path, help="Output PNG path or output folder.")
    parser.add_argument("--ink", default="#810036", type=parse_hex, help="Target ink hex (default: #810036).")
    parser.add_argument("--threshold", type=int, default=246, help="White cutoff 1..255 (default: 246).")
    parser.add_argument("--gamma", type=float, default=0.9, help="Alpha gamma curve >0 (default: 0.9).")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Input not found: {args.input}", file=sys.stderr)
        return 2

    if args.input.is_dir():
        count = 0
        for item in sorted(args.input.iterdir()):
            if item.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                out_file = args.output / f"{item.stem}.png"
                w, h = convert_image(item, out_file, args.ink, args.threshold, args.gamma)
                print(f"OK {item.name} -> {out_file.name} ({w}x{h})")
                count += 1
        print(f"Batch converted {count} file(s) to #{args.ink[0]:02X}{args.ink[1]:02X}{args.ink[2]:02X}")
        return 0

    w, h = convert_image(args.input, args.output, args.ink, args.threshold, args.gamma)
    print(f"Wrote: {args.output} ({w}x{h}) ink=#{args.ink[0]:02X}{args.ink[1]:02X}{args.ink[2]:02X}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
