# ASSET_AUDIT.md — Staged Media vs Missing Artwork Audit

> Last synced against `mahik504` public GitHub repos & `reference/elaine/` measurements.

## 1. Assets Already Staged in `portfolio-inputs/` (VERIFIED)

| Category | Location | Files Present | Notes / Readiness |
|---|---|---|---|
| GitHub Profile Art | `portfolio-inputs/identity/github-profile/` | `source-photo.jpg`, `source-prepped.png`, `portrait-ascii.svg`, `solar-about.svg`, `solar-orbits.svg`, `solar-planets.svg`, `solar-log.svg`, `solar-rhythm.svg`, `moon-01..04.svg`, `btn-*.svg` | `source-photo.jpg` is motion-blurred night shot — good mood photo, NOT clear enough alone for avatar/character likeness. Need sharp daylight portrait! |
| AstroVerse Media | `portfolio-inputs/project-media/astroverse/` | `astrolens-cockpit.png`, `astrolens-specs.png`, `architecture.svg`, `fig_pipeline.png`, `fig_evomoe_pub.png`, `fig_lightcurves.png`, `fig_cases.png`, `fig_cached_curves.png`, `fig_depth_comparison.png`, `fig_parameters.png` | **READY** — crisp light-theme UI cockpit + publication-grade diagrams! |
| XplainAI Media | `portfolio-inputs/project-media/xplainai/` | `01_hero_workspace_canvas.png`, `02_live_research_cockpit.png`, `03_3d_evidence_constellation.png`, `04_settings_and_models.png`, `05_about_epistemic_specs_modal.png`, `01-hero-studio.png`, `02-2d-flow-dag.png`, `03-3d-spatial-topology.png`, `04-sources-dossier.png`, `05-voice-telemetry.png`, `06-vision-scanner.png` | **READY** — real cockpit, 2D DAG, 3D constellation, and sources dossier! |
| Creative Lab Media | `portfolio-inputs/project-media/creative-lab/` | `code-and-paint/*.webp` + `og-image.jpg`; `code-colors/*.webp` (acrylic, bronze, chrome, clay, foam, graffiti, hylics, ink, linocut, pencil, riso, water, watercolour) | **READY** — real rendered brushstroke outputs for Lab page! |
| Orchestra Media | `portfolio-inputs/project-media/orchestra/` | `desktop.png`, `tablet.png`, `mobile.png` *(WARNING: test fixture only!)* | **INVALID FOR SHOWCASE** — those 3 PNGs are from a coffee roastery test fixture, NOT Orchestra UI! Need real CLI capture + custom diagram. |

## 2. Critical Missing Assets (Blockers Before Phase 4 / Launch)

1. **Identity Assets (`portfolio-inputs/identity/`):**
   - Sharp portrait photo(s) of Mahi (for About page polaroids & character likeness)
   - `resume.pdf` (latest public-safe version)
   - `mahaveer-signature.png` (optional real pen signature on white paper)
   - Candid workspace / IIIT Pune / MIT-WPU photos (`portfolio-inputs/personal-photos/`)
2. **Original Orbital Observatory Hand-Drawn Layers (`portfolio-inputs/illustrations/`):**
   - Character turnaround sheet -> Avatar (`585x545`), Standing (`4000x3000`), Shadow (`4000x3000`), Seated (`4000x3000`), 5-frame Walk Cycle (`800x600`), Peeking (`275x284`)
   - Hero Top Scene (`4000x3000` shared artboard): `observatory-platform-bg.png` (transparent sky gap behind gantry pillar), `research-shuttle-layer.png`
   - Hero Bottom Scene: `observation-bay-bg.png` (`4000x3000`, cut-out transparent windows!), `orbit-strip.webp` (`4000x676`, seamless horizontal tile)
   - Ticket & Stamp: `mission-stamp-art.png` (`3042x2994`), `stamp-cursor.png`, `click-to-launch.png` (`1601x171`), `ticket-hand.png` (`1425x1958`)
   - Sidebar skyline strip (`2400x360` seamless)
   - About scene (`2360x1640` behind + `1394x421` shuttle + `2360x1640` front + sketchbook + 5 interest icons `~100x84` scaled from `400x340`)
   - Footer end-of-orbit scene (`1497x640`, crisp white/cream ink on transparent), Companion (`587x714`, rover/cat/satellite), 404 scene (`1672x1316`), Doodles (`doodle-hint`, `doodle-divider-arrow`, `doodle-github-peek`, `doodle-debug-reaction`, `favourite-illustration`)
3. **Project Evidence Gaps:**
   - **Orchestra Workflow:** Real redacted terminal output (`orchestra doctor` / `orchestra classify`) + clean `#810036` architecture graphic.
   - **Limitless Claude:** Real redacted terminal output (`limitless doctor`) + priority routing/failover diagram.
   - **Optional 5–8s OBS loops:** `astroverse-demo.mp4`, `xplainai-demo.mp4` for hover/case-study motion.
