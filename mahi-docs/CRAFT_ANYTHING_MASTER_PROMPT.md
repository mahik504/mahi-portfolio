# CRAFT_ANYTHING_MASTER_PROMPT.md — Complete Master Prompt & Guide for Craft Anything

> **Purpose:** Use this prompt to test **Craft Anything** at full fidelity (giving it our complete Orbital Observatory spec, exact colour tokens, asset rules, verified GitHub facts, real project screenshots, and explicit fixes for every issue seen in the v1 prototype at `http://127.0.0.1:64877/`).
> *(Meanwhile, we will still execute the clean Phase 0 → Phase 8 engineering build inside `C:\Users\Asus\Projects\mahi-portfolio` with Antigravity + Codex CLI.)*

---

## Step 1: What Files & Links to Give Craft Anything Together
Attach or point Craft Anything to **all three** of these:
1. **`portfolio2026-7-main.zip`** — STRICTLY as visual composition, proportion, spacing, and interaction-density reference (ZERO copied files, ZERO Elaine names/routes/art).
2. **`mahi-portfolio` (`C:\Users\Asus\Projects\mahi-portfolio` zipped OR GitHub repo `https://github.com/mahik504/mahi-portfolio`)** — Already contains our full `agent-docs/`, `mahi-docs/`, `scripts/tint_lineart.py`, and **60+ verified real screenshots/diagrams** inside `portfolio-inputs/project-media/` (`astroverse/`, `xplainai/`, `creative-lab/`) and `portfolio-inputs/identity/github-profile/`.
3. **Copy-paste the Master Prompt in Step 2 below** (and optionally drop a sharp portrait photo of yourself + `resume.pdf` before running!).

---

## Step 2: Copy-Paste Master Prompt for Craft Anything

```text
Build a flagship, illustration-led, animation-rich personal developer portfolio for Mahaveer Singh Gehlot ("Mahi" / GitHub: mahik504) inspired by the layout grammar, bento discipline, layered parallax choreography, and playful craft of the attached `portfolio2026-7-main.zip` — rebuilt 100% originally for Mahi's identity, engineering projects, and visual world.

Also read the attached/linked `mahi-portfolio` repository (`AGENTS.md`, `agent-docs/REFERENCE_RECON.md`, `agent-docs/DESIGN.md`, `agent-docs/MOTION_SPEC.md`, `agent-docs/PROJECT_FACTS.md`, `agent-docs/ASSET_MANIFEST.md`, `mahi-docs/DRAWING_AND_ASSET_GUIDE.md`) and use the real screenshots/diagrams already staged inside `mahi-portfolio/portfolio-inputs/project-media/`.

======================================================================
1. CREATIVE DIRECTION: "THE ORBITAL OBSERVATORY"
======================================================================
Translate the reference's train-station journey into Mahi's original **Orbital Observatory** — a quiet, tactile, hand-drawn scientific field journal & mission log:
- Train Journey         -> Orbital Expedition & Field Log
- Boarding Ticket       -> Mission Pass (`MISSION 001`, `FROM: PUNE -> TO: ORBIT`, `PASSENGER: YOU!`, live `Asia/Kolkata` `IST` clock)
- Train Platform        -> Observatory Launch Platform (gantry pillar on left, railings, research shuttle gliding in behind the pillar)
- Train Interior        -> Observation Bay Window (4 transparent viewport panes revealing a seamlessly scrolling orbital horizon/satellite strip behind them)
- Walking Girl          -> Male Explorer character (based strictly on Mahi; NEVER assume glasses, backpack, or random Chinese characters like "浩" — leave face clean/minimalist if no clear portrait is supplied yet!)
- Train Stations / Nav  -> 4 Orbital Navigation Stops (`home`, `work`, `about`, `play`)
- Footer Station + Cat  -> Quiet End-of-Orbit Landing Pad + Mini Rover (or Satellite) companion with interactive speech bubbles

STRICT ORIGINALITY BOUNDARY:
- Zero mention of Elaine Yu anywhere in code, routes, meta tags, alt text, or UI.
- Zero legacy slugs like `/ibm-z-devops` (my v1 prototype kept that route — remove it completely!).
- Zero railway text like `终点 · END` or `PLT-01`.
- Never copy the reference's IBM striped-M / eye-cloud graphic for AstroVerse.

======================================================================
2. EXACT COLOUR SYSTEM (DO NOT USE HOT PINK)
======================================================================
Use `#810036` deep wine-magenta (NOT neon/hot pink `#D60065`). Route 100% of colours through CSS variables in `tokens.css`:
- `--brand`:        #810036   (Outer page background, sidebar, nav backdrop, primary line-art ink & borders)
- `--brand-dark`:   #560024   (Work footer strip, `.site-footer` background, pressed states)
- `--brand-bright`: #A6144F   (Hover highlights, active interactive accents)
- `--brand-soft`:   #DFB6C6   (Secondary subtle ink hatching / window fill)
- `--brand-wash`:   #F6E9EE   (Subtle tag & button hover washes)
- `--paper`:        #FBF8F6   (Warm archival paper accents)
- `--surface`:      #FFFFFF   (Crisp bento hero panels, work cards, ticket card, speech bubbles)
- `--ink`:          #221319   (High-contrast plum-graphite body & heading text on light panels)
- `--ink-muted`:    #6E5660   (Secondary metadata, timestamps, muted tags)
- `--stamp`:        #0B6E63   (Deep teal reserved ONLY for stamped Mission Pass seal + splatter)
- `--accent-brass`: #B58338   (6px live telemetry dot only; never small text)

Typography:
- Display Serif: `Noto Serif JP` (light 300 for name & section headings, 700 for card titles)
- Mono UI / Body / Data: `Space Mono`
- Handwritten Annotations: `Caveat` (small notes/ticket callouts only — never paragraphs)

======================================================================
3. EXACT LAYOUT, PROPORTIONS & FIXES OVER V1
======================================================================
Prefer Vite MPA (Vanilla HTML/CSS/ES Modules + GSAP) matching the reference's light weight, OR if building in Vite + TS, preserve these exact measured proportions with ZERO clipping or overflow:

Desktop (`1440×900`):
- Top `#main-nav` (`height: ~78px`, `100%` width): 4 evenly spaced stops (`home`, `work`, `about`, `play`) ALL visible above the fold. Do NOT push `play` off the right edge!
- `.page-body`: 2-column CSS Grid `200px 1fr` (`overflow: hidden` inside `calc(100vh - 78px)`).
- Fixed Left Sidebar (`.left-col`, `200px` wide):
  - Hand-drawn explorer avatar (`64px`, hover speech bubble)
  - Name (`Mahaveer / Gehlot.` or `Mahi.` in `40px` `Noto Serif JP` light)
  - Short tagline: `"I build systems that think, explain, and create."`
  - 3 compact verified facts:
    1. `@MIT-WPU` — `B.Tech CSE · AI & Data Science`
    2. `@CSI MIT-WPU` — `Technical Member`
    3. `OPEN SOURCE` — `Explainable ML & Agent Infra`
  - `.sidebar-walk` (`140px` tall): seamless observatory skyline scrolling behind a smooth walking explorer animation
  - `RECRUITER MODE` button at bottom (toggles instant summary panel w/ live `Asia/Kolkata` `IST` clock, links, verified projects, and resume download)
- Right Content (`.right-scroll`, `height: 100%; overflow-y: auto; overflow-x: hidden;`):
  - **Hero (`.panels`, `height: 100%` above the fold at `1440×900`!):**
    - `.row-top` (`flex: 1`, `grid-template-columns: 0.85fr 1fr`, `gap: 10px`): Left panel = `01` Mission Pass; Right panel = Observatory Launch Platform. Neither panel may clip horizontally off the right edge!
    - `.panel-bottom` (`flex: 0.75`): Wide Observation Bay panoramic window panel.
  - **Selected Work (`#work`):**
    - `grid-template-columns: 200px 1fr` (left title column `STOP 01 / Selected Work.`, right **2-column** card grid `repeat(2, 1fr); gap: 14px` — do NOT collapse to 1 giant column on desktop or clip `"Selected Work."`!).
    - Include **4 Flagship Cards (2×2)** + **1 Full-Width (`grid-column: 1 / -1; aspect-ratio: 21/8`) "How I built this" Card**!
  - **Footer:** Darker `#560024` band with centered **white-ink (`#FFFFFF`)** end-of-orbit illustration + interactive companion rover, identity, socials, resume, copyright.

Mobile (`<= 900px`, tested at `390×844` & `360×800`):
- NO desktop-only gate!
- Fixed top 4-stop nav + top-left `38×38` hamburger toggle opening `.left-col` as a slide-in drawer (`min(78vw, 300px)`) with scrim + Escape dismiss.
- Single-column stacked panels (`aspect-ratio: 4/3` for platform, `4/1.8` for observation bay).
- Fix mobile ticket stamping overlap: ensure `"LAUNCH AUTHORIZED"` / instruction text never wraps onto the ticket card border, and keep the stamp scale/position clean so ticket metadata remains readable.
- Ensure `VISIT SITE ↗` badges never collide with tilted browser frames.

======================================================================
4. ILLUSTRATION CRAFT & ANIMATION QUALITY (NO STICK FIGURES!)
======================================================================
- Do NOT produce geometric stick-figure SVGs (no circle heads with two straight stick legs or plain `<rect>` boxes!).
- Create genuine hand-inked editorial field-journal illustrations in `#810036` monoline fountain-pen style on `#FFFFFF` (with `#FFFFFF` crisp lines on `#560024` for the footer), restrained 45-degree hatching, rounded nib caps, and generous `40–60%` calm white negative space.
- Keep hero scene layers cleanly separated on a matching `4:3` (`4000×3000` aspect) coordinate grid:
  1. Launch Platform Background (`z-index: 2`): opaque left gantry column + railings, transparent open sky bay so the shuttle glides **behind** the gantry pillar.
  2. Research Shuttle Layer (`z-index: 1`): glides smoothly from `translate(115%, -6%) rotate(3deg)` to `(0, 0) rotate(0)` after stamping.
  3. Explorer Shadow + Standing Explorer (`z-index: 3 & 4`): subtle `2.6s` idle bob + clickable/tappable hotspot with speech bubble (`waiting` lines before stamp, `launched` lines after stamp).
  4. Observation Bay Interior (`z-index: 2`) with **truly transparent window cutouts** revealing the seamless horizontal `Orbit Strip` (`z-index: 1`) + seated Explorer (`z-index: 3`) fading in after launch.
- Use a single coordinated timeline (GSAP recommended) for:
  `Hover/Focus Scan Beam (850ms)` -> `Click/Enter/Space Stamp (#0B6E63 at pointer coord clamped inside ticket) + Ink Splatter` -> `Shuttle Arrival (1.5s)` -> `Observation Bay Explorer Fade + Seamless Orbit Drift` -> `Typewriter Captions` -> `Explore Cue & ↺ Reset`.
- Fine-pointer desktop only (`(hover: hover) and (pointer: fine)`): custom orbital dot + lagging ring cursor + `"view mission →"` pill over work cards + stamp cursor over Mission Pass. Respect `prefers-reduced-motion: reduce` (render complete final static state).

======================================================================
5. VERIFIED GITHUB PORTFOLIO CONTENT & REAL MEDIA
======================================================================
Use ONLY verified facts and REAL screenshots/diagrams from `mahi-portfolio/portfolio-inputs/project-media/` (never invent fake employers, metrics, testimonials, or awards):

- **Card 01 — AstroVerse / AstroLens** (`/work/astroverse.html`)
  - Subtitle: *Explainable Exoplanet Transit Vetting (`EvoMoE` + `AstroLens` + FastAPI)*
  - **Use real screenshot:** `astrolens-cockpit.png` (inside clean frame or hover reveal) + `fig_pipeline.png` / `fig_evomoe_pub.png` inside case study!
  - **Facts:** 3 experts (Multi-Scale 1D CNN `1,040,321` params, Folded-Sequence Transformer `427,617` params, Physics MLP reading 12 TIC stellar columns) + softmax confidence gate (`1,485,605` total params, `7.64 ms` CPU median in manuscript benchmark). Credit teammates **Shruti Srivastava** and **Taher Babat** (MIT-WPU). Honestly state limitation: catalog-scale precision/recall/AUPRC/ECE remain *Pending Large-Scale Run* in `Model_Card.md`.

- **Card 02 — XplainAI** (`/work/xplainai.html`)
  - Subtitle: *Evidence-First Epistemic Research OS (`EGI 2.0` + 2D/3D Graph)*
  - **Use real screenshots:** `01_hero_workspace_canvas.png`, `02_live_research_cockpit.png`, `03_3d_evidence_constellation.png`, `02-2d-flow-dag.png`, `04-sources-dossier.png`.
  - **Facts:** Decomposes claims, grounds propositions against retrieved source chunks, maps support/contradiction edges across 2D ReactFlow DAG & 3D WebGL constellation, includes native MCP server & Redis circuit breakers. Note association with IIIT Pune hackathon finals without inventing unverified metrics.

- **Card 03 — Orchestra Workflow** (`/work/orchestra-workflow.html`)
  - Subtitle: *Deterministic Control Plane for Multi-Host Coding Agents (`v5.5.0`)*
  - **Visual:** Clean `#810036` orbital control-plane SVG diagram illustrating the 8-stage pipeline (`Discover -> Classify -> Research -> Synthesize -> Design System -> Human Gate -> Implement -> Visual QA -> Iterate`) and capability/executor/memory separation. *(DO NOT use the Coffee Roastery test PNGs.)*
  - **Facts:** Supports Antigravity, Cursor, Claude Code, Codex, and `jcode`; deterministic keyword router (`orchestra compile`), 33 capabilities across 42 domains, strict `NOT_RUN` / `ABSENT` reporting discipline; honest limitation that paired eval `compare.go` stays disabled.

- **Card 04 — Limitless Claude** (`/work/limitless-claude.html`)
  - Subtitle: *Multi-Provider Coding Agent Runtime & Priority Failover Gateway (`v8.5.0`)*
  - **Visual:** Clean `#810036` architectural routing SVG diagram (Client CLI/Desktop -> Limitless -> Local OmniRoute Gateway `127.0.0.1:20128` -> Priority Tiers & Failover Cascade).
  - **Facts:** Node.js `>=22` MIT runtime preventing single-provider rate-limit lock-in via priority routing combos, prompt tiering, and `doctor` diagnostics. Focus on routing architecture without inflating unverified SLA claims.

- **Full-Width Card 05 — Behind the Scenes: How I Built This** (`/how-i-built-this.html`)
  - Wide `21:8` illustrated card spanning both columns showcasing the planning, dual-agent engineering workflow, layered illustrations, and build log.

======================================================================
6. COMPLETE MULTI-PAGE ROUTES TO DELIVER
======================================================================
1. `/` (`index.html`) — Orbital Observatory hero + 2-column Selected Work (4 Flagships + full-span Process card) + Recruiter Mode + End-of-Orbit Footer
2. `/about.html` — Bio, `about-the-orbit.html` link, 3-layer parallax observatory sketchbook, Polaroid photo slots, MIT-WPU / CSI / Open-Source experience, 5 custom `#FFFFFF` ink interest icons
3. `/about-the-orbit.html` — Short essay on why the Orbital Observatory & systems that explain themselves
4. `/play.html` — Interactive `#doodle-canvas` (undo up to 25 steps, clear, stroke count, peeking explorer bubble, Stop 4...04 wrong-orbit graphic) **PLUS** a Creative Lab gallery featuring **Code&Paint** (`v5.0.0`), **Code&Colors** (`v1.0.0`, live `https://code-colors.vercel.app`, using real `.webp` sample artworks from `creative-lab/`), **LYRA** (local operator prototype), and **AirLens** (college AQI visualization).
5. `/how-i-built-this.html` — 3-column layout (`200px` sidebar + `56px` sticky vertical section track + narrative)
6. `/work/astroverse.html`, `/work/xplainai.html`, `/work/orchestra-workflow.html`, `/work/limitless-claude.html` — Reusable case-study layout (`200px` sidebar + `56px` sticky vertical track + ticket-style project meta box + architecture diagrams + real screenshots + limitations)
7. `/404.html` — Wrong-orbit recovery page

Verify the finished build in Playwright across `1440×900` and `390×844` (plus interactive ticket stamp/reset, mobile drawer toggle, all 4 nav stops visible, zero console errors, zero horizontal overflow, and zero overlapping text) before finishing!
```

---

## Step 3: How to Give This to Craft Anything Cleanly
1. **Do NOT overwrite `C:\Users\Asus\Projects\mahi-portfolio` with Craft Anything's output!** Let Craft Anything keep working in `C:\craft_anything` (or a new Craft Anything workspace) so your `mahi-portfolio` repo stays clean for our serious Phase 0–8 build.
2. Zip `C:\Users\Asus\Projects\mahi-portfolio` **WITHOUT** `node_modules/`, `.venv/`, `.git/`, or `reference/` (or just pass the GitHub link `https://github.com/mahik504/mahi-portfolio` + `portfolio2026-7-main.zip`!). Since `mahi-portfolio` is currently **private**, either temporarily give Craft Anything the zipped folder (`agent-docs/`, `mahi-docs/`, `portfolio-inputs/`) or let it read `C:\Users\Asus\Projects\mahi-portfolio` locally on your machine!
3. When you're ready for the **real, Wall-of-Portfolios flagship build**, open a fresh Antigravity chat inside workspace **`C:\Users\Asus\Projects\mahi-portfolio`** with your filled `mahi-docs/INTAKE.md`, portrait photo, and `resume.pdf`, and we'll execute Phase 0 → Phase 8 cleanly step-by-step!
