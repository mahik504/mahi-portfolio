# SOFTWARE_AND_TOOLS.md — Installed SDE, SDKs & Creative Software Guide

Zero additional paid tools (`₹0` extra budget). Here is the verified status of every tool on your machine right now:

## 1. Already Installed & Verified Ready

### Engineering & Dual-Agent Stack
- **Node.js `v24.19.0` & npm `11.17.0`** — Installed & verified.
- **Git & GitHub CLI (`gh`)** — Logged in as `mahik504` with `repo`, `workflow`, `user`, `read:org`, `gist`.
- **Codex CLI (`codex-cli 0.142.2`)** — Installed on PATH (`AppData\Local\Programs\OpenAI\Codex\bin\codex.exe`). *Note from live smoke test:* current OAuth token expired (`401 token_expired`) and configured model (`gpt-5.6-luna`) asked for a newer Codex CLI version — run `codex update` then `codex login` once before running `codex exec`.
- **Orchestra Workflow (`orchestra` + `v5.5.0` skills)** — Installed in `C:\Users\Asus\.gemini\config\skills\` (`ow-reference-forensics`, `ow-site-recon`, `taste-design`, `ow-golden-still`, `build-awwwards-quality-sites`, `ow-motion-engineering`, `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance`, `impeccable`, `unslop`, `ow-qa`, `humanizer`).
- **Node Project SDK (`C:\Users\Asus\Projects\mahi-portfolio\node_modules\`)**:
  - `vite` (`6.4.6`)
  - `gsap` (`^3.13.0`)
  - `roughjs` (`^4.6.6`)
  - `perfect-freehand` (`^1.2.2`)
  - `@fontsource/noto-serif-jp`, `@fontsource/space-mono`, `@fontsource/caveat`
  - `sharp` (`^0.34.1`) & `svgo` (`3.3.5`)
  - `vitest` (`3.2.7`)
  - `@playwright/test` (`1.65.2`) + Chromium 159 (`chromium-1255`) + `@axe-core/playwright`

### Python Asset & Background-Removal Environment (`.venv`)
- **Python `3.12.13` isolated venv (`C:\Users\Asus\Projects\mahi-portfolio\.venv\`)**:
  - `rembg 2.0.90` + `onnxruntime 1.32.0` (local AI background removal via `scripts/remove_bg.py`)
  - `Pillow 13.0.0` + `NumPy 2.5.5` (line-art `#810036` tinting via `scripts/tint_lineart.py` & animated WebP assembly via `scripts/assemble_walk.py`)
  - `imageio-ffmpeg` (bundled static LGPL `ffmpeg` executable right inside `.venv`!)

### Zero-Install Browser Tools (Open-Source, Ready in Chrome)
- **Penpot** (`https://design.penpot.app/`) — Open-source Figma alternative (MPL-2.0) for wireframes & asset boards.
- **Photopea** (`https://www.photopea.com/`) — Browser layer/mask editor for cutting transparent window panes cleanly.
- **Excalidraw** (`https://excalidraw.com/`) — MIT hand-drawn architecture diagrams for Orchestra & Limitless Claude case studies.
- **Squoosh** (`https://squoosh.app/`) — Visual WebP/AVIF compression tuning.

---

## 2. Optional Desktop GUI Apps for Your Own Drawing & Recording
Because our terminal ran non-elevated (`IsAdmin: False`), desktop GUI installers that trigger Windows UAC elevation were NOT forced silently. Run this one-liner in an **Administrator PowerShell** whenever you want them locally (all 100% free & open-source):

```powershell
winget install --id KDE.Krita -e --accept-package-agreements --accept-source-agreements
winget install --id Inkscape.Inkscape -e --accept-package-agreements --accept-source-agreements
winget install --id OBSProject.OBSStudio -e --accept-package-agreements --accept-source-agreements
```
*(Optional if you also want standalone system `ffmpeg` on global PATH outside `.venv`: `winget install --id Gyan.FFmpeg -e` — note `.venv` already includes `ffmpeg` via `imageio-ffmpeg`!)*

---

## 3. Recommended Open-Source GitHub Repositories (Zero Bloat)
Only packages actually needed by the portfolio were installed into `package.json` (`vite`, `gsap`, `roughjs`, `perfect-freehand`, `sharp`, `svgo`, `vitest`, `playwright`, `axe-core`, `@fontsource/*`).
For local AI-assisted drawing on your **RTX 4060 (8GB)** if you prefer local generation over ChatGPT / Antigravity `image-generator`:
- **ComfyUI**: `https://github.com/Comfy-Org/ComfyUI`
- **Krita AI Diffusion**: `https://github.com/Acly/krita-ai-diffusion`
*(Optional — only clone those if you want offline Stable Diffusion inside Krita!)*
