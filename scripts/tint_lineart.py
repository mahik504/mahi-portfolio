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


def exterior_bg_mask(gray: np.ndarray, threshold: int) -> np.ndarray:
    """BFS flood-fill from image border over near-white pixels so enclosed interior fills stay opaque."""
    from collections import deque

    h, w = gray.shape
    is_white = gray >= threshold
    visited = np.zeros((h, w), dtype=bool)
    queue: deque[tuple[int, int]] = deque()

    for x in range(w):
        for y in (0, h - 1):
            if is_white[y, x] and not visited[y, x]:
                visited[y, x] = True
                queue.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if is_white[y, x] and not visited[y, x]:
                visited[y, x] = True
                queue.append((y, x))

    while queue:
        cy, cx = queue.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_white[ny, nx]:
                visited[ny, nx] = True
                queue.append((ny, nx))
    return visited


def convert_image(
    input_path: Path,
    output_path: Path,
    ink: tuple[int, int, int],
    threshold: int,
    gamma: float,
    opaque_interior: bool = False,
) -> tuple[int, int]:
    image = Image.open(input_path).convert("RGBA")
    rgba = np.asarray(image, dtype=np.uint8)
    rgb = rgba[..., :3].astype(np.float32)
    source_alpha = rgba[..., 3].astype(np.float32) / 255.0

    gray = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    darkness = np.clip((threshold - gray) / threshold, 0.0, 1.0)
    ink_alpha = np.power(darkness, gamma) * source_alpha

    out = np.zeros((rgba.shape[0], rgba.shape[1], 4), dtype=np.uint8)
    if opaque_interior:
        # Preserve pure white interior silhouettes behind closed ink contours; remove exterior bg only
        ext_bg = exterior_bg_mask(gray, threshold)
        # Composite target ink over #FFFFFF where inside closed contours
        for c in range(3):
            out[..., c] = np.clip(ink_alpha * ink[c] + (1.0 - ink_alpha) * 255.0, 0, 255).astype(np.uint8)
        fg_alpha = np.where(ext_bg, ink_alpha, source_alpha)
        out[..., 3] = np.clip(fg_alpha * 255.0, 0, 255).astype(np.uint8)
    else:
        out[..., 0] = ink[0]
        out[..., 1] = ink[1]
        out[..., 2] = ink[2]
        out[..., 3] = np.clip(ink_alpha * 255.0, 0, 255).astype(np.uint8)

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
    parser.add_argument(
        "--opaque-interior",
        action="store_true",
        help="Flood-fill exterior white only, keeping enclosed interior fills solid #FFFFFF behind tinted ink.",
    )
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Input not found: {args.input}", file=sys.stderr)
        return 2

    if args.input.is_dir():
        count = 0
        for item in sorted(args.input.iterdir()):
            if item.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                out_file = args.output / f"{item.stem}.png"
                w, h = convert_image(item, out_file, args.ink, args.threshold, args.gamma, args.opaque_interior)
                print(f"OK {item.name} -> {out_file.name} ({w}x{h})")
                count += 1
        print(f"Batch converted {count} file(s) to #{args.ink[0]:02X}{args.ink[1]:02X}{args.ink[2]:02X}")
        return 0

    w, h = convert_image(args.input, args.output, args.ink, args.threshold, args.gamma, args.opaque_interior)
    print(f"Wrote: {args.output} ({w}x{h}) ink=#{args.ink[0]:02X}{args.ink[1]:02X}{args.ink[2]:02X} opaque_interior={args.opaque_interior}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
