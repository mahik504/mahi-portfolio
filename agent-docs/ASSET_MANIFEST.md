# ASSET_MANIFEST.md — Complete 1-to-1 Asset Map & Spec

Every active asset in `reference/elaine/public/` mapped 1-to-1 to Mahi's original **Orbital Observatory** portfolio (`public/`).
- **Rule 1:** Hero main layers share `4000×3000` canvas dimensions and exact origin alignment.
- **Rule 2:** `public/` holds optimized final assets (`WebP`/`AVIF`/`PNG`/`SVG`). Master editable `.kra`/`.svg` source files stay in `portfolio-inputs/` outside `public/`.

## A. Identity & Shell Assets
| Reference Asset | Reference Size | Mahi Target Path (`public/`) | Authoring Size | Format | Status |
|---|---:|---|---:|---|---|
| `updatedpfpicon.png` | `585×545` | `assets/identity/explorer-avatar.png` | `585×545` | Transparent PNG | `MISSING (Draw after portrait)` |
| `updatedfavicon.png` | `585×545` | `favicon.svg` + `favicon.png` | `512×512` | SVG + PNG | `MISSING` |
| `elaine-yu-signature.png` | `1457×279` | `assets/identity/mahaveer-signature.png` | `1457×279` | Transparent PNG | `MISSING (Mahi pen signature)` |
| `resume.pdf` | PDF | `resume.pdf` | PDF | PDF | `MISSING (Mahi PDF)` |
| `og-image.png` | `1200×630` | `og-image.png` | `1200×630` | PNG/WebP | `MISSING (Build in Phase 8)` |

## B. Hero Top-Right — Observatory Launch Platform (`4000×3000` Shared Artboard!)
| Reference Asset | Z | Mahi Target Path (`public/`) | Dimensions | Transparency Requirement |
|---|---:|---|---:|---|
| `platform-bg.png` | `2` | `assets/hero/observatory-platform-bg.png` | `4000×3000` | Foreground gantry pillar/railings **opaque**; sky/launch bay behind pillar **transparent** so shuttle glides behind pillar! |
| `train-layer.png` | `1` | `assets/hero/research-shuttle-layer.png` | `4000×3000` | Isolated research spacecraft/shuttle on **transparent** canvas, aligned to dock right behind pillar |
| `girl-shadow.png` | `3` | `assets/character/explorer-shadow.png` | `4000×3000` | Hatched `#810036` ink shadow on **transparent** canvas |
| `girl-figure.png` | `4` | `assets/character/explorer-standing.png` | `4000×3000` | Rear/3-quarter standing Mahi explorer on **transparent** canvas |

## C. Hero Bottom — Observation Bay Panoramic Window
| Reference Asset | Z | Mahi Target Path (`public/`) | Dimensions | Transparency Requirement |
|---|---:|---|---:|---|
| `buildings-strip.png` | `1` | `assets/hero/orbit-strip.webp` | `4000×676` | Seamless horizontal loop (`left == right` edge): orbital debris/satellites/distant horizon/observatory dishes |
| `train-interior-bg.png` | `2` | `assets/hero/observation-bay-bg.png` | `4000×3000` | Cabin walls, bench, desk, hand-rails **opaque**; rectangular viewport window panes **transparent cutouts**! |
| `girl-sitting.png` | `3` | `assets/character/explorer-seated.png` | `4000×3000` | Seated Mahi explorer looking out/at notebook on **transparent** canvas |

## D. Sidebar Walking Loop
| Reference Asset | Mahi Target Path (`public/`) | Dimensions | Notes |
|---|---|---:|---|
| `city-buildings.png` | `assets/hero/observatory-skyline.png` | `2400×360` | Seamless horizontal loop in white/soft-rose ink on transparent canvas |
| `walking-updated.gif` | `assets/character/explorer-walking.webp` | `800×600` | 5-frame side-profile walk cycle (`8–10 fps`), white/light `#FBF8F6` jacket fill + `#810036` outline on **transparent** canvas |

## E. Mission Pass, Stamp & Hand
| Reference Asset | Reference Size | Mahi Target Path (`public/`) | Target Size | Notes |
|---|---:|---|---:|---|
| `boarding-stamp-art.png` | `3042×2994` | `assets/stamps/mission-stamp-art.png` | `3000×3000` (or SVG) | Circular seal in deep teal (`#0B6E63`) reading `MISSION 001 · ORBITAL PASS · MAHIK504` |
| `boarding-stamp.png` | `2099×1357` | `assets/stamps/stamp-cursor.png` | `~600×400` | Hand-held/rubber-stamp top view used as custom cursor on `#panel-ticket` |
| `clicktostamp.png` | `1601×171` | `assets/stamps/click-to-launch.png` | `1600×170` | Handwritten `#810036` callout (`click to launch!` or `click to stamp!`) |
| `holding-hand-v2.png` | `1425×1958` | `assets/stamps/ticket-hand.png` | `1425×1958` | Sketched hand holding lower-right corner of pass on **transparent** canvas |

## F. About Page, Footer, 404 & Doodles
| Reference Asset | Reference Size | Mahi Target Path (`public/`) | Target Size | Notes |
|---|---:|---|---:|---|
| `about-station-behind.png` | `2360×1640` | `assets/about/about-observatory-behind.png` | `2360×1640` | Sketchbook parallax back layer |
| `about-train-body.png` | `1394×421` | `assets/about/about-shuttle-body.png` | `1394×421` | Middle shuttle moving horizontally on scroll |
| `about-station-front.png` | `2360×1640` | `assets/about/about-observatory-front.png` | `2360×1640` | Foreground structural beam layer (sky cutout) |
| `about-sketchbook.png` | `911×715` | `assets/about/about-sketchbook.png` | `911×715` | Open field-notebook page backdrop |
| `about-popup.png` | `2360×1640` | `assets/about/about-popup.png` | `2360×1640` | Decorative field-note corner pop |
| `about-icon-*.png` (5 files) | `~99×84` (`400×340` src) | `assets/about/icon-{coding,cinema,writing,music,space}.png` | `400×340` | White/cream ink line doodles on transparent for About page |
| `footer-platform.png` | `1497×640` | `assets/footer/footer-observatory.png` | `1497×640` | Quiet landing deck in **crisp white ink** on transparent (sits on `#560024`) |
| `footer-cat.png` | `587×714` | `assets/footer/companion-rover.png` | `587×714` | Sketched mini rover/cat companion in **white/soft-rose** on transparent |
| `404updated.jpeg` | `1672×1316` | `assets/doodles/404-observatory.png` | `1672×1316` | Explorer at wrong orbital bay ("STOP 4...04 — Wrong Orbit") |
| `doodle-peek.png` | `275×284` | `assets/doodles/doodle-peek.png` | `275×284` | Explorer peeking over the Play doodle canvas top border |
| `doodle-hint.png` | `833×238` | `assets/doodles/doodle-hint.png` | `833×238` | Handwritten arrow/note inside Play canvas (`draw something!`) |
| `doodle-divider-arrow.png` | `114×128` | `assets/doodles/doodle-divider-arrow.png` | `114×128` | Tiny downward arrow between 404 panel & canvas |
| `how-built-doodle.png` | `314×420` | `assets/doodles/how-built-doodle.png` | `314×420` | Builder Mahi holding wrench/pen on `how-i-built-this` |
| `scrapped-cry.png` | `268×277` | `assets/doodles/scrapped-cry.png` | `268×277` | Stressed/crying explorer doodle next to "scrapped ideas" |
| `github-peek.png` / `github-peek-full.png` | `584×334` | `assets/doodles/github-peek.png` (+ `-light.png`) | `584×334` | Explorer face-planted on laptop above GitHub chart |
| `fav-illustration.png` | `640×514` | `assets/doodles/favourite-illustration.png` | `640×514` | Hover popup illustration on `how-i-built-this` |
| `how-i-built-this-thumb.png/.gif` | `1260×480` / `1920×1080` | `assets/projects/how-built-thumb.webp` (+ video loop) | `1920×730` (`21:8`) | Wide observatory desk/window scene for full-width card on Home |

## G. Real Project & Personal Media (`public/projects/` & `public/photos/`)
- `projects/astroverse/`: `astrolens-cockpit.webp`, `astrolens-specs.webp`, `fig_pipeline.webp`, `fig_evomoe_pub.webp`, `architecture.svg`, optional `astroverse-demo.mp4`
- `projects/xplainai/`: `01_hero_workspace_canvas.webp`, `02_live_research_cockpit.webp`, `03_3d_evidence_constellation.webp`, `02-2d-flow-dag.webp`, `04-sources-dossier.webp`, optional `xplainai-demo.mp4`
- `projects/orchestra/`: bespoke `#810036` 8-stage architecture SVG + real CLI terminal capture (`orchestra-cli.webp`)
- `projects/limitless/`: bespoke `#810036` OmniRoute priority-cascade SVG + real CLI `doctor` capture (`limitless-cli.webp`)
- `projects/lab/`: synced `code-and-paint` / `code-colors` `.webp` artworks
- `photos/`: `portrait-main.webp`, `workspace-desk.webp`, `campus-hackathon.webp` (all approved by Mahi!)
