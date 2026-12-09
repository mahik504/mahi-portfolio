# SCREENSHOT_AND_PHOTO_GUIDE.md — Photos, Resume & OBS Media Checklist

## 1. Already Synced Automatically From Your GitHub Repos
We already pulled verified real project assets into `portfolio-inputs/` so you do NOT need to hunt for them:
- **`portfolio-inputs/project-media/astroverse/`**: `astrolens-cockpit.png`, `astrolens-specs.png`, `architecture.svg`, `fig_pipeline.png`, `fig_evomoe_pub.png`, `fig_lightcurves.png`, `fig_cases.png`
- **`portfolio-inputs/project-media/xplainai/`**: `01_hero_workspace_canvas.png`, `02_live_research_cockpit.png`, `03_3d_evidence_constellation.png`, `04_settings_and_models.png`, `02-2d-flow-dag.png`, `04-sources-dossier.png`
- **`portfolio-inputs/project-media/creative-lab/`**: Real generative painting samples from `Code&Paint` and `Code&Colors` (`acrylic.webp`, `bronze.webp`, `chrome.webp`, `clay.webp`, `foam.webp`, `graffiti.webp`, `hylics.webp`, `ink.webp`, `linocut.webp`, `pencil.webp`, `riso.webp`, `water.webp`, `watercolour.webp`, `og-image.jpg`)
- **`portfolio-inputs/identity/github-profile/`**: `portrait-ascii.svg`, `solar-*.svg`, `moon-*.svg`, `source-photo.jpg`, `source-prepped.png`

*(Note: We discovered the 3 PNGs in `orchestra-workflow/runtime/testdata/phase7-qa/` were just a coffee-roastery test fixture, so we will NOT use those!)*

---

## 2. Personal Files You Need to Drop Into `portfolio-inputs/`

### A. Identity (`portfolio-inputs/identity/`)
- [ ] **`portrait-main.jpg`** — Clear, sharp, well-lit portrait photo (square or 3:4). Needed for both About page polaroids AND so your explorer illustration actually resembles **you**!
- [ ] **`resume.pdf`** — Your latest, verified, public-safe resume PDF.
- [ ] **`signature.png`** *(optional)* — Sign `"Mahaveer"` or `"Mahi"` with black pen on plain white paper, snap a flat crisp photo, and drop it here (we'll extract transparent `#810036` ink!).

### B. Authentic Photos for About Polaroids (`portfolio-inputs/personal-photos/`)
*(Our About page displays 4 tilted Polaroid cards on desktop just like the reference — pick 2 to 4 real moments you're happy sharing publicly!)*
- [ ] `photo-1.jpg` — Portrait ("Hi! I'm Mahi")
- [ ] `photo-2.jpg` — Your late-night desk / monitor setup / notebook sketches
- [ ] `photo-3.jpg` — IIIT Pune hackathon or MIT-WPU / CSI team moment *(only with teammate permission if faces appear)*
- [ ] `photo-4.jpg` — Candid coffee / stargazing / hobby shot

### C. Missing Project Captures (`portfolio-inputs/project-media/`)
1. **Orchestra Workflow (`orchestra/`)**:
   - Open terminal in your `orchestra-workflow` repo, clear any personal paths/secrets, run `orchestra doctor` or `orchestra plan --task "..."`, and capture a crisp clean screenshot (`orchestra-cli.png`).
   - We will also render a crisp `#810036` orbital control-plane SVG diagram directly from `ARCHITECTURE.md`!
2. **Limitless Claude (`limitless-claude/`)**:
   - Capture a clean redacted terminal output of `limitless doctor` / priority-routing status (`limitless-cli.png`) — mask any local user directories or API hints before saving!
3. **Optional 5–8s OBS Studio Loops (`astroverse-demo.mp4`, `xplainai-demo.mp4`, `lab-demo.mp4`)**:
   - Record at `1920×1080` or clean `16:9` browser window (hide bookmarks bar & devtools!).
   - Perform ONE calm interaction for 5–8 seconds (e.g., clicking a star target in AstroLens or orbiting the 3D evidence constellation in XplainAI).
   - We'll compress them into crisp muted `MP4` / `WebM` loops via `ffmpeg` (much sharper & smaller than 12MB GIFs!).
