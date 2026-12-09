# DEPENDENCIES.md — Open-Source Stack & Tooling Ledger

> Zero paid dependencies. Every tool and npm library below is open-source or free-to-use without commercial add-on cost.

## Node.js Runtime & Dev Dependencies (`package.json`)
| Package | Version Pin | License | Role |
|---|---|---|---|
| `vite` | `^6.3.5` | MIT | Multi-page HTML build & dev server |
| `gsap` | `^3.13.0` | Standard GSAP Free License (no-cost commercial/personal) | Single-timeline launch choreography + ScrollTrigger |
| `roughjs` | `^4.6.6` | MIT | Sketchy vector frames / orbital arcs if needed |
| `perfect-freehand` | `^1.2.2` | MIT | Organic pressure-sensitive ink strokes on Play doodle canvas |
| `@fontsource/noto-serif-jp` | `^5.2.5` | OFL-1.1 | Self-hosted display serif |
| `@fontsource/space-mono` | `^5.2.5` | OFL-1.1 | Self-hosted technical monospace |
| `@fontsource/caveat` | `^5.2.5` | OFL-1.1 | Self-hosted handwritten accents |
| `sharp` | `^0.34.1` | Apache-2.0 | Automated WebP/AVIF resizing & asset verification |
| `svgo` | `^3.3.2` | MIT | SVG cleanup & optimization |
| `vitest` | `^3.1.3` | MIT | Unit tests for ticket state machine & IST clock |
| `@playwright/test` | `^1.52.0` | Apache-2.0 | Cross-viewport browser E2E + screenshot baselines |
| `@axe-core/playwright` | `^4.10.2` | MPL-2.0 | Automated WCAG accessibility assertions |

## Creative & Media Desktop Tools (Zero Cost / Open-Source)
- **Krita** (`KDE.Krita`, GPL): Hand-drawn layered illustrations (`4000×3000`) and onion-skinned 5-frame walk cycle.
- **Inkscape** (`Inkscape.Inkscape`, GPL): Clean vector mission stamp, orbital trajectories, handwritten vector callouts, About icons.
- **Penpot** (Browser `design.penpot.app`, MPL-2.0): Open-source wireframe & asset-board layout alternative to Figma.
- **OBS Studio** (`OBSProject.OBSStudio`, GPL-2.0): Clean 16:9 / 4:3 dashboard & terminal recordings.
- **FFmpeg** (`Gyan.FFmpeg`, LGPL/GPL): Convert OBS captures to silent looped MP4/WebM & animated WebP.
- **Python `Pillow` + `NumPy` + `Rembg`**: Single-ink `#810036` line-art conversion (`scripts/tint_lineart.py`) & clean alpha isolation.
