# REFERENCE_RECON.md — Reverse-Engineering Audit of Reference Design & Architecture

> **Source studied:** `reference/elaine/` (`ela1ne0/portfolio2026-7` @ `cca617e5038a7d1c172cd9ff3c8e1545790d38e5`) and live browser measurements of `https://www.elaineyu.design/` at `1440×900` and `390×844`.
> **Boundary:** Design, layout, proportion, and interaction study ONLY. Zero code, CSS, HTML, copy, or image assets from the reference may enter production, and zero mention of Elaine Yu may appear on the live site.

---

## 1. Executive Technical Findings (OBSERVED)

### Stack & File Topology
- **Build tool:** Vite `^8.0.12` configured as a multi-page MPA (`vite.config.js` with `rollupOptions.input` entries for `main`, `about`, `play`, `work`, case studies, story page, and build journal).
- **Zero UI framework:** Vanilla HTML + CSS + ES modules (`package.json` has only `vite`, `gh-pages`, `@vercel/analytics`).
- **Animation:** Reference used pure CSS transitions/keyframes, `setTimeout` chains (`src/js/ticket.js`), `IntersectionObserver` (`src/js/nav.js`), and `requestAnimationFrame` (`src/js/cursor.js`, `src/js/hackduke-thumbnail-reveal.js`).
  - **Defect detected in reference:** `ticket.js` sets `TRAIN_SLIDE_DURATION = 1100`, whereas `layout.css` defines `.layer-train { transition: transform 2s cubic-bezier(0.16, 1, 0.3, 1); }`. Also uses hardcoded colours (`#1a52d4`) in `layout.css`, `ticket.css`, inline `<style>` blocks in `about.html`, `play.html`, and case studies instead of purely reading `tokens.css`.
  - **Our upgrade:** Replace `setTimeout` chains with **one single GSAP timeline** (`MOTION_SPEC.md`) and strictly route **100% of colours** through `src/css/tokens.css` (verified by `npm run audit:colors`).

### Measured Desktop Geometry (`1440×900` Live Render — OBSERVED)
- **`#main-nav`**: `y: 0`, `width: 1440px`, `height: 78.67px`, `padding: 30px 0 10px 0`, `border-bottom: 1px solid rgba(255,255,255,0.08)`.
  - Track has `.train-nav__line` (1.5px translucent line) + `.train-nav__fill` (1.5px solid white width animated via JS stop fractions) + 4 evenly distributed `<li class="train-nav__stop">` (`home`, `work`, `about`, `play`), each `342×38px` with an `18px` circular dot and `12px` mono label below.
- **`.page-body`**: `display: grid; grid-template-columns: 200px 1fr; overflow: hidden;` inside `height: 100%` viewport (`flex: 1; min-height: 0;`).
- **`.left-col` (Fixed Identity Rail)**: `x: 0, y: 78.67px, width: 200px, height: 821.33px`, `padding: 28px 16px 24px 28px`.
  - Contains: `56px` (or `72px` via `avatar-bubble.css`) circular/hand-drawn avatar (`updatedpfpicon.png`), display serif name (`Noto Serif JP`, `40px`, light 300, line-height `1.1`), caption quote (`13px` mono), 3 bold-handle + role fact items, `.sidebar-walk` (`height: 140px` looping `city-buildings.png` behind `walking-updated.gif`), and `#recruiter-toggle` button (`RECRUITER MODE`) at bottom.
- **`.right-scroll`**: Independent internal scroll container (`height: 100%; overflow-y: auto; overflow-x: hidden;`).
- **`.panels` (Above-the-Fold 3-Panel Hero)**: `height: 100%`, `padding: 20px 40px 36px 12px`, `gap: 14px`.
  - **`.row-top`** (`flex: 1`): `display: grid; grid-template-columns: 0.85fr 1fr; gap: 10px;` -> measured `1185.33px × 429.33px`.
    - **`.panel-ticket`**: `540.01px × 429.33px`, `#FFFFFF`, `border-radius: 6px`, top-left numbered badge `01`, handwritten `clicktostamp.png` prompt, centered ticket card (`width: 70%` inside `.ticket-anchor`) with SVG `#roughen` filter wobbly border, perforation line + circular top/bottom notches (`background: var(--brand)`), live clock + date, `holding-hand-v2.png` bottom-right corner.
    - **`.panel-platform`**: `635.32px × 429.33px`, `#FFFFFF`, `border-radius: 6px`.
  - **`.panel-bottom`** (`flex: 0.75`): measured `1185.33px × 322px`, `#FFFFFF`, `border-radius: 6px`.
- **Important `tokens.css` vs `layout.css` discrepancy (OBSERVED):** `tokens.css` defines `--panel-top-height: 320px` and `--panel-bottom-height: 290px`, but `layout.css` never applies them—the actual desktop proportions come from `.panels { height: 100%; }` + `.row-top { flex: 1; }` (`429.33px`) + `.panel-bottom { flex: 0.75; }` (`322px`)!

### Hero Layer Stacking Secret (`layout.css` lines 444–544 — OBSERVED)
- **Top-Right Panel (`.panel-platform`)**:
  - `z-index: 1` → `.layer-train` (`train-layer.png`, `4000×3000`), starts `translate(115%, -6%) rotate(3deg)`, slides to `(0, 0) rotate(0deg)`.
  - `z-index: 2` → `.layer-bg` (`platform-bg.png`, `4000×3000`): foreground pillar & railings are opaque white+ink while sky/track gap is transparent, so the incoming vehicle glides **behind** the platform pillar while remaining in front of the background!
  - `z-index: 3` → `.layer-girl-shadow` (`4000×3000` transparent PNG)
  - `z-index: 4` → `.layer-girl` (`4000×3000` transparent PNG, subtle `2.6s` `translateY(-4px)` idle bob) + `.girl-hotspot`
  - `z-index: 5` → `.caption-platform` (mono caption box in solid primary fill with white border & text)
- **Bottom Panoramic Panel (`.panel-bottom`)**:
  - `z-index: 1` → `.layer-buildings` (`buildings-strip.png`, `4000×676`, `repeat-x`, `background-size: auto 50%`, `background-position: center 15%`, animates `0` to `-4000px` over `25s linear infinite`, initially paused)
  - `z-index: 2` → `.panel-illustration--train` (`train-interior-bg.png`, `4000×3000`, windows are **transparent cutouts** so the scrolling strip shows exclusively inside the window frames!)
  - `z-index: 3` → `.layer-passenger` (`girl-sitting.png`, `4000×3000`, fades in `opacity: 0 -> 1` after arrival)
  - `z-index: 5` → `.caption-train`

### Selected Work, Footer & Secondary Pages (OBSERVED)
- **`.work-section` (`#work`)**: `grid-template-columns: 200px 1fr; padding: 48px 44px 0;`.
  - Left rail: `STOP 01` uppercase mono micro-label + `Selected Work.` (`40px` `Noto Serif JP` light).
  - Right grid (`.work-grid-equal`): **2-column grid** (`repeat(2, 1fr); gap: 14px`), despite legacy HTML comment saying "3-column". Cards use `aspect-ratio: 4/3` with bottom-left `.work-panel__caption` overlay box (`border: 1.5px solid primary`), optional `VISIT SITE ↗` top-right pill, desktop-wide (`>=1401px`) hover popout card (`.work-panel__popout`, fixed-positioned so `.right-scroll` doesn't clip it), and full-width (`grid-column: 1 / -1; aspect-ratio: 21/8`) "Behind the scenes / How I built this" feature card.
- **`.site-footer`**: Darker shade (`--brand-dark`), centered line-art illustration in **white/cream ink** directly on the dark background (`footer-platform.png` `480px` wide) + interactive companion revealing when scrolled to bottom (`distanceFromBottom <= 4px`), bottom 2-col grid (identity + tagline left, icon links + resume + copyright right).
- **Case Studies & Journal Pages**: 3-column desktop grid (`200px 56px 1fr`) adding a sticky vertical `.cs-track-nav` stop rail (`56px`) between the sidebar and `.right-scroll`, ticket-style metadata grid (`.cs-ticket`), narrative sections (`01`..`05`), stat callouts with left accent border, and bottom `"next stop →"` bar.
- **`about.html`**: Includes `#fun-word` custom wavy underline + cursor-trailing symbol micro-effect, floating polaroids (`>=1401px`), 3-layer parallax `.about-sketchbook` window (`2360×1640` behind + `1394×421` moving body + `2360×1640` front), community cards, and 5 icon-led interest rows.
- **`play.html`**: Features interactive `#doodle-canvas` with custom SVG pencil cursor, grid-paper CSS background, undo stack (25 snapshots), clear button, stroke counter, peeking character bubble, and animated sweat-drop SVG.
- **Mobile (`<=900px`) Live Behavior (OBSERVED)**: Live production site already removed the `.desktop-gate` block! Top `#main-nav` becomes `position: fixed; top: 0;` (`padding-top: 88px` on `.page-body`), `.left-col` turns into a `min(78vw, 300px)` slide-in drawer toggled by `.sidebar-toggle` (`38×38px` top-left hamburger), `.row-top` and `.work-grid-equal` collapse to `1fr`, `.panel-platform` locks `aspect-ratio: 4 / 3`, `.panel-bottom` uses `aspect-ratio: 4 / 1.8`, and `cursor.js` + hover-only listeners are gated behind `window.matchMedia('(hover: hover) and (pointer: fine)')`.

---

## 2. Mechanism vs Identity Translation Map

| Reference Mechanism (Keep Principle) | Orbital Observatory Translation (Original to Mahi) | Forbidden Identity (NEVER Ship) |
|---|---|---|
| 4-stop top progress rail (`home/work/about/play`) | Same 4-stop orbital track + scroll-spy + `aria-current` | Any mention of "train", "train-nav" copy, or Elaine's routes |
| Fixed `200px` sidebar + walking loop + Recruiter Mode | Mahi avatar, `Mahaveer.` / `Mahi.`, verified `@MIT-WPU` / `@CSI` / `OPEN SOURCE` facts, walking explorer over observatory skyline, Recruiter Mode w/ live `IST` clock | Elaine's face, Duke/IBM/Mercor facts, girl walk GIF |
| Interactive scan-and-stamp ticket + hand | **Mission Pass (`MISSION 001`)**: `FROM: PUNE` → `TO: ORBIT`, `PASSENGER: YOU!`, live `IST` clock, `click to authorise launch`, original hand & orbital stamp | Elaine's hand, `PLT-01`, `elaine's 2026-7 portfolio`, `boarding-stamp-art.png` |
| 2-panel top + panoramic bottom layered arrival | **Observatory Launch Platform** (`observatory-platform-bg` + `research-shuttle-layer` sliding behind gantry pillar + `explorer-standing`) & **Observation Bay** (window cutouts revealing `orbit-strip` + `explorer-seated`) | Train cars, station columns, city buildings, seated girl |
| 2-col Selected Work grid + full-span process card | 4 Engineering Missions (`AstroVerse`, `XplainAI`, `Orchestra Workflow`, `Limitless Claude`) with real screenshots/diagrams + full-span `How I built this` card | IBM Z DevOps, HackDuke storefront, HealthHound |
| Interactive footer companion + bubbles | Quiet **End-of-Orbit Landing Deck** + **Rover / Satellite companion** (Mahi's choice) with understated engineering quips | `终点 · END`, vending machine, cat (`喵喵喵`) |
| Play doodle pad + About parallax sketchbook | **Lab / Sketchbook** (orbital telemetry doodle canvas w/ `perfect-freehand` + Code&Paint/Code&Colors showcase) & **About** w/ 3-layer observatory parallax | `404updated.jpeg` construction figure, Strava/Beli/Duke copy |
