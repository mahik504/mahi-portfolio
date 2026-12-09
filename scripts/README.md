# Asset & Verification Scripts

- **`tint_lineart.py`**: Converts clean black-on-white monochrome drawings into transparent `#810036` (or `--ink #FFFFFF`) RGBA PNGs. Supports single files or directories (`--input dir --output outdir`). Never use on portraits, photos, or screenshots.
- **`remove_bg.py`**: Local AI background removal using `rembg` inside `.venv` to isolate transparent layers cleanly.
- **`assemble_walk.py`**: Combines sequential transparent walk PNG frames into an `800×600` animated WebP (and optional GIF fallback).
- **`inspect_assets.mjs`**: Uses `sharp` to inspect every image under `portfolio-inputs/` (or any specified folder) and prints pixel dimensions, alpha status, and byte size.
- **`audit_colors.mjs`**: Scans production files (`index.html`, `src/`, etc.) for leftover legacy cobalt/ink colours (`#1a52d4`, etc.), `elaine` references, or un-tokenised hex literals.
