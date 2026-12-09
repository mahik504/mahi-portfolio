# START HERE — Mahi's Master Roadmap

Welcome to your clean portfolio command center: **`C:\Users\Asus\Projects\mahi-portfolio`**
GitHub Repository: **`https://github.com/mahik504/mahi-portfolio`** *(currently private while we build — flip to public anytime with `gh repo edit --visibility public`)*

---

## 1. What We Have Already Done (Pre-Phase 0 Complete)
- **Reverse-Engineered the Reference Completely:** Inspected both the source repository (`reference/elaine/`, kept read-only & gitignored) and the live production website across desktop (`1440×900`) and mobile (`390×844`). Caught critical layout details (such as live responsive mobile drawer behavior, real `429px` / `322px` desktop hero panel proportions, behind-pillar shuttle z-ordering, and `2-column` Selected Work grid).
- **Created Your Project + GitHub Repo:** Local git repo + private GitHub remote `mahik504/mahi-portfolio`.
- **Installed Your Complete SDK & Scripts:** `Vite`, `GSAP`, `RoughJS`, `Perfect-Freehand`, `@fontsource` self-hosted fonts, `Sharp`, `SVGO`, `Vitest`, `@playwright/test`, `@axe-core/playwright`, plus `scripts/tint_lineart.py`, `scripts/inspect_assets.mjs`, and `scripts/audit_colors.mjs`.
- **Synced Your Real Project Media:** Automatically pulled verified screenshots & diagrams from your GitHub repos (`AstroVerse`, `XplainAI`, `Code&Paint`, `Code&Colors`, `mahik504`) into `portfolio-inputs/`.
- **Cleanly Divided Documentation:**
  - `agent-docs/` -> Everything Antigravity (Hydrogen) and Codex CLI follow.
  - `mahi-docs/` -> Everything **you** read, decide, draw, capture, or feed to Codex.
- **Did NOT Start Premature Website Coding:** As you requested, zero production HTML/CSS/JS has been written yet so we lock Phase 0 facts and Phase 1 visual stills first!

---

## 2. The Exact 4-Step Flow From Here

### Step 1: Fill Out [`mahi-docs/INTAKE.md`](./INTAKE.md) (10–15 minutes)
Confirm your display name (`Mahaveer.` vs `Mahi.`), tagline, current academic year, CSI / IIIT Pune hackathon exact details, companion mascot choice (mini rover vs cat vs tiny satellite), and your exact personal contributions on AstroVerse, XplainAI, Orchestra Workflow, and Limitless Claude.

### Step 2: Gather Your Photos, Resume & Captures ([`SCREENSHOT_AND_PHOTO_GUIDE.md`](./SCREENSHOT_AND_PHOTO_GUIDE.md))
Drop into `portfolio-inputs/`:
- Sharp portrait photo(s) (needed so our explorer character actually looks like **you**!)
- Updated `resume.pdf`
- Real CLI captures for **Orchestra Workflow** and **Limitless Claude** (since those repos don't have UI screenshots yet)
- Optional 5–8s OBS clips of **AstroLens** and **XplainAI**

### Step 3: Approve Phase 0 + Phase 1 Golden Stills
Once you reply with `INTAKE.md` (or fill it in and tell Antigravity), we run **Phase 0 -> Phase 1**, generating **1440×900 desktop** and **390×844 mobile** visual stills in your exact `#810036` **Orbital Observatory** palette (`#FFFFFF`/`#FBF8F6` panels, `#810036` ink, `#560024` deep burgundy footer, `#0B6E63` stamp teal, `#B58338` brass micro-dot). **Zero website code starts until you approve those stills.**

### Step 4: Produce Your Custom Illustrations Together ([`DRAWING_AND_ASSET_GUIDE.md`](./DRAWING_AND_ASSET_GUIDE.md))
You can draw directly in **Krita / Inkscape**, OR use our copy-paste style-locked prompts with Antigravity's built-in `image-generator` / ChatGPT Plus / local ComfyUI on your RTX 4060, then convert them cleanly into exact `#810036` transparent layers using `scripts/tint_lineart.py` + Krita layer cutouts!

---

## 3. Your `mahi-docs/` Reading Map
1. [`INTAKE.md`](./INTAKE.md) — **Read & fill this first!**
2. [`DRAWING_AND_ASSET_GUIDE.md`](./DRAWING_AND_ASSET_GUIDE.md) — Exact 1-to-1 asset map, Krita/Inkscape instructions & all image generation prompts.
3. [`SCREENSHOT_AND_PHOTO_GUIDE.md`](./SCREENSHOT_AND_PHOTO_GUIDE.md) — What photos, resume, and OBS recordings to supply.
4. [`CODEX_PROMPTS_FOR_MAHI.md`](./CODEX_PROMPTS_FOR_MAHI.md) — Copy-paste prompts to have Codex CLI / ChatGPT Plus help alongside Antigravity.
5. [`SOFTWARE_AND_TOOLS.md`](./SOFTWARE_AND_TOOLS.md) — Status of every installed tool & open-source creative app.
6. [`PHASE_CHECKLIST.md`](./PHASE_CHECKLIST.md) — Milestone tracker from Phase 0 to live Vercel deployment.
