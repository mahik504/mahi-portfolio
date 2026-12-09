# PHASE_PROMPTS.md — Step-by-Step Prompts for Antigravity + Codex

Execute **one phase at a time**, stopping at each human approval gate.

---

## Phase 0 — Verify Intake & Deepen Recon (Before Any Code)
**Antigravity Prompt:**
> Read `AGENTS.md`, `mahi-docs/INTAKE.md`, `agent-docs/REFERENCE_RECON.md`, and `agent-docs/CONTENT_AUDIT.md`. Incorporate Mahi's latest answers in `mahi-docs/INTAKE.md` and inspect any new files dropped into `portfolio-inputs/`. Run `npm run assets:inspect` and run a `codex exec -s read-only` cross-check against `reference/elaine/`. Produce an updated `agent-docs/docs/TASKS.md` listing confirmed facts, resolved blockers, and any remaining `[[TODO]]`. Do NOT write production website code yet. Stop for approval.

## Phase 1 — Golden Stills Gate (`ow-golden-still`)
**Antigravity Prompt:**
> Load `taste-design`, `ow-golden-still`, and `ow-design-intelligence`. Using `agent-docs/DESIGN.md` and `agent-docs/REFERENCE_RECON.md`, create high-fidelity **desktop (`1440×900`)** and **mobile (`390×844`)** golden still mockups inside `.orchestra/design-lab/golden-stills/` (throwaway preview HTML/assets only, NO production `src/` writes). Match the exact panel proportions (`200px` sidebar, `0.85fr / 1fr` top split, `flex: 0.75` panoramic bay, `2-col` Selected Work + full-span card) in Mahi's `#810036` Orbital Observatory palette. Capture screenshots at both viewports, state `PASS` or `FAIL`, and wait for Mahi's approval.

## Phase 2 — Static Vite MPA Skeleton (Desktop + Mobile)
**Antigravity + Codex Prompt:**
> Golden stills are approved. Implement the static Vite multi-page skeleton (`vite.config.js`, `src/css/tokens.css`, `src/css/layout.css`, `src/css/components/ticket.css`, `index.html`, `about.html`, `play.html`, `about-the-orbit.html`, `how-i-built-this.html`, `work/*.html`, `404.html`) using vanilla HTML/CSS/ES modules and `@fontsource` self-hosted fonts. Use clearly labeled aspect-matched SVG/PNG placeholders in `public/` until final art arrives. Include the responsive mobile drawer (`<=900px`) with zero desktop-only gate. Run `npx vite build`, `npm run audit:colors`, inspect all routes in headless browser/Playwright across `1440×900` and `390×844`, and stop for approval.

## Phase 3 — Single GSAP Launch Sequence & Micro-Interactions
**Codex + Antigravity Prompt:**
> Following `agent-docs/MOTION_SPEC.md`, delegate core state machine & unit tests (`src/js/scene-sequence.js`, `src/js/mission-pass.js`, `src/js/clock.js`, `tests/*.test.js`) to Codex CLI (`workspace-write` on dedicated branch), and have Antigravity integrate the visual scan line, clamped `#0B6E63` stamp + splatter, behind-pillar shuttle entrance (`4000×3000`), seated explorer fade, seamless orbit strip, `IST` clock, fine-pointer custom cursor, speech bubbles (mouse + tap + Escape), and `prefers-reduced-motion` static fallback. Verify every state (`IDLE`, `SCANNING`, `STAMPING`, `SHUTTLE_ARRIVAL`, `EXPLORER_REVEAL`, `ORBIT_MOVEMENT`, `EXPLORE`, `RESET`) and stop for approval.

## Phase 4 — Original Artwork Generation / Integration & Contact Sheet
**Mahi + Antigravity + Codex Prompt:**
> Inspect every file in `portfolio-inputs/illustrations/` and `portfolio-inputs/identity/` using `npm run assets:inspect`. Tint clean monochrome white-bg line art to `#810036` via `scripts/tint_lineart.py` (never photos/screenshots). Build a visual contact sheet verifying matching `4000×3000` layer alignment, transparent observation-bay window cutouts, seamless edges on `orbit-strip.webp` and `observatory-skyline.png`, and responsive `WebP` compression via `sharp`/`ffmpeg`. Swap placeholders in `public/`, run layer-alignment screenshots at `1440×900` and `390×844`, and stop for Mahi's visual sign-off.

## Phase 5 — Selected Work Grid & 4 Fact-Checked Case Studies
**Antigravity + Codex Prompt:**
> Build the Selected Work grid (`AstroVerse`, `XplainAI`, `Orchestra Workflow`, `Limitless Claude` + full-span `How I built this` card) using verified media from `portfolio-inputs/project-media/`. Author all 4 case studies strictly from `agent-docs/PROJECT_FACTS.md` and Mahi's confirmed `INTAKE.md` roles, including the sticky vertical track nav (`200px 56px 1fr`), ticket-style metadata grid, architecture visuals, and honest limitations. Run `humanizer` review and link/image verification. Stop for approval.

## Phase 6 — About, About-the-Orbit, Play/Lab Studio, Process Log & Footer
**Antigravity Prompt:**
> Complete `about.html` (real photos, 3-layer parallax observatory sketchbook, 5 custom interest icons, community timeline), `about-the-orbit.html`, `play.html` (`404`-themed wrong-orbit panel + `perfect-freehand` doodle pad + Code&Paint / Code&Colors / LYRA / AirLens creative gallery), `how-i-built-this.html`, interactive footer companion, and `404.html`. Verify mouse, touch, and keyboard flows across every page and stop for approval.

## Phase 7 — Full Playwright + Axe + Lighthouse QA (`ow-qa`, `impeccable`, `unslop`)
**Codex + Antigravity Prompt:**
> Run `agent-docs/QA_CHECKLIST.md` end-to-end. Have Codex CLI execute automated Playwright + `@axe-core/playwright` suites across `1440×900`, `1280×800`, `1024×768`, `768×1024`, `390×844`, and `360×800` (testing keyboard Tab, Enter/Space ticket launch, reset, mobile drawer, reduced motion, console/network errors, `npm run audit:colors`). Have Antigravity run `impeccable` and `unslop` visual critique against approved golden stills + Lighthouse audit. Fix all defects, rerun checks, write `agent-docs/QA_REPORT.md` with observed outputs only, and stop for approval.

## Phase 8 — Final Production Build & Deployment
**Codex + Antigravity Prompt:**
> Prepare `dist/` via `npm run build`, verify `resume.pdf`, `og-image.png`, `favicon`, `sitemap.xml`, `robots.txt`, canonical/OG tags, and zero leaked `reference/` or `elaine` strings. Verify clean `git status` and push to `mahik504/mahi-portfolio`. Provide Vercel deployment steps and post-deploy smoke checklist for Mahi.
