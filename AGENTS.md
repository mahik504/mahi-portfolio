# AGENTS.md — Mahaveer Singh Gehlot Portfolio ("The Orbital Observatory")

> **Authoritative Project Contract** for **Antigravity (Gemini Hydrogen Extra High)** and **Codex CLI**.
> Both agents must read this file and the linked contracts in `agent-docs/` before making any edit.

---

## 1. Mission & Non-Negotiable Visual Direction

Build a custom, hand-illustrated, animation-rich personal developer portfolio for **Mahaveer Singh Gehlot (`mahik504`)**.

- **Direction:** **The Orbital Observatory** — a hand-drawn scientific field journal & mission-log universe.
- **Structural Benchmark:** Measured desktop composition, panel rhythm, four-stop route navigation, fixed identity sidebar, ticket scan-and-stamp launch choreography, two-column Selected Work grid, independent About / Play (Lab) / Build-Journal / Story / Case-Study routes, and micro-interaction craft of the `reference/elaine/` layout.
- **Originality Boundary:** Zero Elaine code, HTML/CSS/JS copy-paste, artwork, character, signature, photos, logos, or copy may enter production. Keep `reference/elaine/` read-only and gitignored. Never mention Elaine Yu anywhere on the public site.
- **Primary Colour:** `#810036` (Deep Wine / Magenta) on `#FFFFFF` / `#FBF8F6` archival paper panels with `#560024` deep burgundy footer/surfaces, `#A6144F` bright accent, `#DFB6C6` soft rose ink shading, `#F6E9EE` blush tint, `#221319` plum ink, `#6E5660` muted ink, `#0B6E63` stamp teal, and `#B58338` brass micro-accent.

---

## 2. Dual-Agent & Zero-Extra-Spend Operating Contract

### Approved Paid Resources
- **Antigravity Pro** (Gemini Hydrogen Extra High)
- **ChatGPT Plus / Codex CLI** (frontier Codex coding/review model via `codex exec` or interactive Codex)
- **Additional Software Budget:** `₹0` (open-source first: Vite, Vanilla HTML/CSS/ES modules, GSAP core/Timeline/ScrollTrigger, RoughJS, Perfect-Freehand, Fontsource, Sharp, SVGO, Vitest, Playwright, Axe-core, Krita, Inkscape, Penpot, OBS Studio, FFmpeg, Rembg/Pillow).

### Complementary Ownership (Never Edit Same Files Simultaneously)
| Agent | Primary Ownership | Reviewer |
|---|---|---|
| **Antigravity (Hydrogen)** | Reference forensics, art direction, `DESIGN.md`, golden stills, HTML/CSS layout, typography, UI micro-interactions, browser visual QA | **Codex** |
| **Codex CLI** | Architecture review, central GSAP timeline state machine, asset-processing/validation scripts, Vitest unit tests, Playwright + Axe E2E suite, build/perf audit | **Antigravity** |
| **Mahaveer (Owner)** | `mahi-docs/INTAKE.md` facts, portrait & personal photos, resume PDF, original character turnaround & layered drawings (or approval of generated drafts), real OBS recordings, phase gate approvals | — |

Use separate Git branches or worktrees whenever both agents work concurrently. Every handoff between Antigravity and Codex must list: changed files, commit hash, commands run, screenshot paths, and any `NOT_RUN` checks.

---

## 3. Hard Technical & Orchestra 5.5.0 Constraints

1. **Stack:** Vite (multi-page MPA) + Vanilla HTML + CSS Custom Properties (`src/css/tokens.css`) + ES Modules. **No React, Next.js, Tailwind, or jQuery.**
2. **Orchestra 5.5.0 Integration:**
   - Follow `agent-docs/ORCHESTRA_WORKFLOW_GUIDE.md` for capability routing (`ow-reference-forensics`, `ow-site-recon`, `taste-design`, `ow-golden-still`, `build-awwwards-quality-sites`, `ow-motion-engineering`, `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance`, `impeccable`, `unslop`, `ow-qa`).
   - Do not install competing scroll engines (no Lenis alongside native scroll + ScrollTrigger).
   - Do not add a decorative 3D Three.js galaxy backdrop (`ow-3d-engineering` stays unloaded unless explicitly approved for a Lab module).
   - Do not invent facts, metrics, dates, awards, testimonials, or unverified benchmark numbers. Missing facts remain `[[TODO: confirm ...]]`.
3. **Motion & State Ownership:**
   - Single GSAP timeline owns the launch sequence (`IDLE -> SCANNING -> READY -> STAMPING -> SHUTTLE_ARRIVAL -> EXPLORER_REVEAL -> ORBIT_MOVEMENT -> EXPLORE -> RESET`). Never chain independent `setTimeout` timers like the reference did.
   - CSS handles simple hover/focus/idle transitions only when GSAP is not animating that same transform/opacity property.
   - `prefers-reduced-motion: reduce` must render the complete composed final state cleanly.
4. **Responsive Non-Negotiable:**
   - Desktop mirrors the fixed `200px` sidebar + independent `.right-scroll` + full-viewport bento hero (`~0.85fr / 1fr` top row, `flex: 0.75` panoramic lower panel) + 2-column Selected Work grid + full-span "How I built this" card.
   - Mobile/tablet uses an accessible off-canvas sidebar drawer (`#sidebar-toggle` + scrim), stacked panels, full tap/keyboard parity, and **NO desktop-only hard gate**.
   - Custom cursor only loads when `(hover: hover) and (pointer: fine)` matches; never rely on hover-only controls.
5. **Colour & Legacy Audit:**
   - Every colour must resolve through `src/css/tokens.css`. Run `npm run audit:colors` before any phase sign-off. Zero `#1a52d4` / `#153fb0` / `#1a2744` / `#c8001e` or `elaine` literals allowed.

---

## 4. Personal Visual Asset Rules

- Base the Explorer character strictly on Mahi's approved reference photo / character sheet (`portfolio-inputs/identity/`). Do not invent facial hair, glasses, backpacks, or accessories not approved by Mahi.
- Maintain shared artboards (`4000x3000` for hero platform & observation-bay layers; `2360x1640` for About layers) so parallax layers align natively without arbitrary CSS offset hacks.
- Keep text/numbers/labels live in HTML/SVG on the Mission Pass and captions — never bake live text into raster backgrounds.
- Only run `scripts/tint_lineart.py` on clean monochrome black-on-white line art. Never tint photographs, portraits, signatures, or product screenshots.
- Keep `portfolio-inputs/` and raw `.kra`/`.svg` master art outside `public/` and `dist/`.

---

## 5. Mandatory Phased Gate Workflow

1. **Read First:** `agent-docs/MASTER_PROMPT.md`, `agent-docs/PHASE_PROMPTS.md`, `agent-docs/REFERENCE_RECON.md`, `agent-docs/DESIGN.md`, `agent-docs/MOTION_SPEC.md`, `agent-docs/ASSET_MANIFEST.md`, `agent-docs/PROJECT_FACTS.md`, `mahi-docs/INTAKE.md`.
2. **Never Skip Gates:**
   - Phase 0 (Recon & Fact Audit) -> Owner Approval
   - Phase 1 (Design Contract & Golden Stills) -> Owner Approval (`ow-golden-still` PASS/FAIL)
   - Phase 2 (Static Vite MPA Scaffold) -> Owner Approval
   - Phase 3 (Ticket & Scene GSAP State Machine) -> Owner Approval
   - Phase 4 (Original Artwork Integration & Contact Sheet) -> Owner Approval
   - Phase 5 (Work Grid & 4 Fact-Checked Case Studies) -> Owner Approval
   - Phase 6 (About, About-the-Orbit, Play/Lab Doodle Studio, How-I-Built-This, 404) -> Owner Approval
   - Phase 7 (Playwright Multi-Viewport + Axe Accessibility + Lighthouse QA) -> Owner Approval
   - Phase 8 (Production Build & Vercel / GitHub Pages Deploy) -> Final Sign-Off
3. Update `agent-docs/docs/TASKS.md` at every milestone. Never report a skipped check as `PASS`; mark it `NOT_RUN`.
