# CRAFT_ANYTHING_MASTER_PROMPT.md — Upgraded v3 Master Prompt & Audit Fix Guide for Craft Anything

> **Purpose:** Upgraded visual + architectural + Nano Banana 3 prompt built directly from auditing **Craft Anything v2** (`http://127.0.0.1:57848/` in `C:\craft_anything\app`) against the live inspiration (`https://www.elaineyu.design/` + `portfolio2026-7-main.zip`).
> Targets **Wall of Portfolios / Awwwards craft quality**, **100% original doodle identity based on Mahi's real photos**, and **zero layout/contrast/asset bugs**.

---

## Step 1: Give Craft Anything All Verified Project Inputs Together

Before pasting Step 2, make sure Craft Anything can read:
1. **`C:\Users\Asus\Projects\mahi-portfolio`** (GitHub: `https://github.com/mahik504/mahi-portfolio`) — Now updated with:
   - Mahi's 3 sharp portrait photos in `portfolio-inputs/identity/` (`portrait-main.jpg`, `portrait-evening-shirt.jpg`, `portrait-mirror-brown.jpg`)
   - Mahi's 5 personal lifestyle/adventure photos in `portfolio-inputs/personal-photos/` (`mountain-ridge-action.jpg`, `snow-peaks-goggles-bw.jpg`, `waterfall-bw.jpg`, `skyline-motion-blur.jpg`, `night-skyline-bridge-bw.jpg`)
   - 60+ real project media assets in `portfolio-inputs/project-media/` (`astroverse/`, `xplainai/`, `creative-lab/code-colors/`)
   - Updated `mahi-docs/INTAKE.md`, `mahi-docs/DRAWING_AND_ASSET_GUIDE.md`, and verified `agent-docs/` (`DESIGN.md`, `MOTION_SPEC.md`, `PROJECT_FACTS.md`, `REFERENCE_RECON.md`)
   - Python ink-tint & transparency helpers (`scripts/tint_lineart.py`, `scripts/remove_bg.py`, `scripts/assemble_walk.py`, `scripts/inspect_assets.mjs`)
2. **`C:\Users\Asus\Projects\mahi-portfolio\reference\elaine\`** (`portfolio2026-7-main.zip` + live screenshots in `reference/elaine-live-screenshots/`) — Visual craft & choreography benchmark only (zero copied identity/routes/art).
3. **Target workspace to upgrade:** **`C:\craft_anything\app`** (plus inspect Mahi's real repos on GitHub `https://github.com/mahik504` and locally in `C:\Users\Asus\Projects\`).

---

## Step 2: Copy-Paste v3 Upgrade Master Prompt for Craft Anything (Hydrogen + Nano Banana 3)

```text
Upgrade the Orbital Observatory portfolio in `C:\craft_anything\app` from its current v2 draft (~21–45% likeness) to a 10/10 Wall-of-Portfolios flagship experience inspired by the editorial craft, whimsical doodle art style, tactile interactions, and spatial proportions of `https://www.elaineyu.design/` (`portfolio2026-7-main.zip`) — rebuilt 100% originally for Mahaveer Singh Gehlot ("Mahi" / GitHub: `mahik504`).

Read ALL updated inputs first:
- `C:\Users\Asus\Projects\mahi-portfolio\mahi-docs\INTAKE.md`
- `C:\Users\Asus\Projects\mahi-portfolio\mahi-docs\DRAWING_AND_ASSET_GUIDE.md`
- `C:\Users\Asus\Projects\mahi-portfolio\agent-docs\PROJECT_FACTS.md`, `DESIGN.md`, `MOTION_SPEC.md`
- Mahi's REAL photos staged in:
  - `C:\Users\Asus\Projects\mahi-portfolio\portfolio-inputs\identity\portrait-main.jpg`
  - `C:\Users\Asus\Projects\mahi-portfolio\portfolio-inputs\identity\portrait-evening-shirt.jpg`
  - `C:\Users\Asus\Projects\mahi-portfolio\portfolio-inputs\identity\portrait-mirror-brown.jpg`
  - `C:\Users\Asus\Projects\mahi-portfolio\portfolio-inputs\personal-photos\*`
- `C:\Users\Asus\Projects\mahi-portfolio\reference\elaine-live-screenshots\` (especially `step_8.png`, `step_10.png`, `step_12.png`, `step_14.png`)

You MAY use Orchestra Workflow skills (`taste-design`, `gsap-core`, `gsap-timeline`, `impeccable`, `unslop`), Nano Banana 3 image generation, and MIT open-source packages (`@fontsource/*`, `gsap`, `perfect-freehand`, `roughjs`, `Nodlik/react-pageflip` or clean CSS 3D flipbook). Do NOT bloat the stack with paid services or heavy 3D canvases.

Fix EVERY single defect audited in the current `http://127.0.0.1:57848/` build:

======================================================================
1. BIGGEST FIX: TRUE DOODLE ART STYLE + CHARACTER LIKENESS (NO SEMI-REALISM!)
======================================================================
Why v2 missed the reference feel: your current illustrations (`explorer-avatar.png`, `explorer-standing.png`, `explorer-seated.png`, `explorer-walking.webp`, `how-built-thumb.png`, `about-sketchbook.png`) look like detailed semi-realistic anime/portrait sketches with fine face cross-hatching and jagged white edge halos.

Regenerate ALL character, hero, scene, and doodle illustrations using Nano Banana 3 + Python ink conversion (`scripts/tint_lineart.py` + `scripts/remove_bg.py`) following the EXACT Reference Doodle DNA:
- **Bold Flat-Fill Minimalist Doodle Style:** Rounded friendly sketchbook proportions, thick-thin monoline outer contours (`#810036`), minimal expressive dot/pill eyes, simple nose/smile curves, max 3–5 clothing fold lines, ZERO fine cheek/chin portrait cross-hatching, ZERO white edge halo noise!
- **SOLID `#810036` FILLED HAIR MASS:** Like Elaine's solid blue hair silhouette, Mahi's character MUST have **solid `#810036` wine-magenta filled messy wavy hair** modeled strictly on `portrait-main.jpg` and `portrait-evening-shirt.jpg` (no invented glasses! relaxed open-collar overshirt / jacket / clean tee vibe).
- **Clean Opaque `#FFFFFF` Interior Fills:** Keep solid `#FFFFFF` inside character bodies, shuttles, pillars, and walls so overlapping layers never show through transparent ink lines.
- **Fix `explorer-walking.webp` (`800×600`, <= 60KB):** Current v2 walk breaks limbs/judders frame-to-frame. Generate a crisp 5-frame side-profile doodle walk sheet aligned strictly to identical head-top height, hip anchor, and foot baseline with solid `#810036` filled hair + solid `#FFFFFF` outfit outlines, looping seamlessly at 9–10 fps without stride clipping.
- **Fix `orbit-strip.webp` (Bottom Hero Panorama Window Contrast):** Current v2 Observation Bay panes look washed-out ~95% empty white. Make `orbit-strip.webp` a HIGH-CONTRAST **solid `#810036` deep space / cosmic panorama with crisp `#FFFFFF` cutout stars, observatory domes, crescent moon, satellites, and a subtle UFO Easter egg**, scrolling endlessly behind the 4 transparent window cutouts — matching the rich atmospheric density of the reference!

======================================================================
2. SIDEBAR IDENTITY, READABILITY & "MAHI" TYPOGRAPHIC LOCKUP
======================================================================
- **Full Name:** Display Mahi's full name **`Mahaveer` / `Singh Gehlot.`** (NEVER drop "Singh"!). Keep elegant editorial sizing (`Noto Serif JP` / `Instrument Serif` light `300`) so it breaks cleanly over 2 lines without cramping.
- **Stylized `Mahi` Display Signature Lockup:** Pair an iconic aesthetic display serif italic / bespoke SVG brush script lockup **`Mahi`** in key touchpoints (Footer identity alongside `[doodle-avatar] Mahi`, About flourish, custom `MG` / `Mahi` emblem favicon) so both his iconic nickname `Mahi` and full name `Mahaveer Singh Gehlot` shine.
- **Fix Blurred/Cramped `@MIT-WPU` & `@CSI MIT-WPU` Sidebar Badges (`global.css`):** Bold `Space Mono 700` at `11px` blurs `@` into `MIT-WPU` on dark wine (`#810036`). Switch `--font-mono` cleanly to crisp **`JetBrains Mono`** or **`IBM Plex Mono`** (load exact weights `400`, `500`, `600` via `@fontsource`), set weight `500–600`, letter-spacing `0.06em`, `font-size: 11.5px`, add clean spacing after `@` (`@ MIT-WPU`, `@ CSI MIT-WPU`), and refine row spacing.

======================================================================
3. HERO TICKET (`MISSION 007`), LARGE STAMP CURSOR & EASTER EGGS
======================================================================
- **Mission Code Upgrade:** Change `MISSION 001` everywhere (`HomePage.tsx`, `mission-stamp-art`, `portfolio.ts`) to **`MISSION 007`** / **`AGENT 007`**.
- **Fix Micro-Sized Stamp Cursor (`global.css:120`):** Currently `.cur-stamp` is tiny `44×44px`! Enlarge it to a crisp tactile **`124×124px`** tilted wooden rubber stamp (`stamp-cursor.png`) following mouse smoothly over `#panel-ticket`, with a subtle press/rotate feedback on click and playful horizontal reject shake if clicked off-ticket.
- **Keep Ticket Card Pure & Airy:** Remove the cluttered box badge `STAMPED · HAVE A SAFE FLIGHT` and `[explore missions v] [reset]` buttons crowding the top/bottom center of `#panel-ticket`. Above the ticket, show ONLY crisp large hand-lettered ink **`CLICK TO STAMP`** (fades cleanly when stamped); reveal a subtle unobtrusive bottom corner `↺ reset · missions ↓` pill ONLY after stamping.
- **Add Interactive Micro-Details & Personality Easter Eggs:** Clickable speech bubbles across avatar, platform standing explorer, docked shuttle (`AGENT 007 docked cleanly`), and tiny interactive cosmic doodles (wink star, tiny alien/UFO peeking when hovered) without cluttering calm negative space.

======================================================================
4. WORK SECTION: FIX ORCHESTRA, LIMITLESS & "HOW I BUILT THIS"
======================================================================
- **Fix Cards `03 · Orchestra Workflow` & `04 · Limitless Claude` (`5c136159.png`):** Current SVG wireframes blend invisibly into `#FFFFFF`, overlap `.work-panel__caption` at bottom-left, and clip nodes at corners/top-right `VIEW REPO ↗`.
  - Generate **custom high-contrast Nano Banana 3 editorial visuals / stylized cockpit compositions** on rich contrasting surfaces (e.g., `#4B0825` deep wine-plum dark console card for Orchestra Workflow showing 8-step control plane flow & multi-host routing; `#F6E9EE` / `#221319` contrasting editorial schematic card for Limitless Claude showing OmniRoute `127.0.0.1:20128` 3-tier failover) with built-in safe quiet zones (`bottom-left 45%×35%` and `top-right 25%×15%`) so `.work-panel__caption` and `VIEW REPO ↗` NEVER collide with diagram lines or clip edges!
- **Fix `How I built this site` (`how-built-thumb.png` `21:8`):** Current card wastes 60% empty white space on the left because `object-fit: contain; object-position: right bottom`.
  - Compose a **full-bleed saturated `#810036` observatory window panorama** filling the left & middle with puffy white doodle clouds, constellations, tiny hanging planet mobile, and clean contrast, while Mahi's flat-fill doodle explorer sits sketching/reading at a desk with a notebook & mug on the right — matching Elaine's blue-sky window energy 1:1 in wine-magenta!

======================================================================
5. FOOTER: FULL-WIDTH OBSTACLE ROVER LOOP + `Mahi` + REAL PLAYLISTS
======================================================================
- **Animate Mars Rover Across the FULL Footer Width (`#site-footer`):** Don't trap `companion-rover.png` statically inside the centered 500px landing pad!
  - Render the centered white-ink observatory landing pad (`footer-observatory.png`), and beneath/across it render a **full-viewport-width dashed lunar/Martian surface track (`100%` of footer width)** with a small sketched moon rock / crater obstacle mid-track:
  - GSAP / CSS loop: Rover drives continuously left -> right across the ENTIRE footer -> bumps/crashes lightly into the crater/rock obstacle (mini chassis tilt, comic `"!?"` spark bubble, slight bounce-hop over rock) -> lands cleanly on wheels -> zooms off the right viewport edge -> wraps smoothly back in from the left edge! Clicking toggles pause + cycles Mahi's playful rover quips; honor `prefers-reduced-motion`.
- **Footer Signature & Both Spotify Playlists (`Layout.tsx`):**
  - Replace `[avatar] Mahaveer` with `[doodle-avatar] Mahi` (stylish editorial display serif italic / bespoke calligraphic lockup alongside subtle handwritten SVG flourish).
  - Replace `github.com/mahik504 ↗` in `.footer-tagline` with Mahi's TWO verified Spotify playlists:
    - **`made with ♥, In Love 🤌🏻💗 ↗ & Just Me 😮‍💨🫶🏻 ↗, and a few too many open terminals...`**
    - Links:
      - `In Love 🤌🏻💗` -> `https://open.spotify.com/playlist/6xlec9SO8IscuNYJNLJuqF`
      - `Just Me 😮‍💨🫶🏻` -> `https://open.spotify.com/playlist/00ROXXH5UQeUfrjA04bcLc`

======================================================================
6. ABOUT PAGE: INTERACTIVE 4-PAGE SKETCHBOOK, REAL PHOTOS & MAHI VOICE
======================================================================
- **Replace Flat Static `about-sketchbook.png` (Empty Right Page Bug!) with Interactive 4-Page Flip Sketchbook:**
  - Build a true **1–4 spread interactive flipbook** (using MIT `Nodlik/react-pageflip` or tactile 3D page-turn curl component; click left/right page corners or `< Prev / 01-04 / Next >` controls).
  - Every spread pairs **Elaine-style doodle scene on one page** + **intentional mixed typography & personal story on the facing page**:
    1. `Spread 01 — The Curious Mind`: Early curiosity, taking systems apart, refusing black boxes.
    2. `Spread 02 — Proof Over Hype`: Shipping `AstroVerse`, `XplainAI`, `Orchestra`, `Limitless` line by line.
    3. `Spread 03 — Kinetic Discipline`: Gym weights, competitive gaming focus, late-night rides & chasing light with a camera.
    4. `Spread 04 — Built Different / Notes`: Quiet writing, poetic edge, Spartan persistence (*"outlast, outthink, outbuild"* — confident, sharp, never cringe).
- **Humanized Poetic + Gen-Z Ambitious Copy & Tasteful Quoted Lines:**
  - Rewrite generic AI bio boilerplate into Mahi's real voice — blending coding obsession with his hobbies (**gaming, sports, gym, riding, photography, writing**), relentless drive to win, and poetic sharpness. Add curated subtle quote callouts in muted `#6E5660` / `#221319` (`"` marks) ONLY where typography breathes beautifully.
- **Upgrade Observatory Parallax & Doodle Stickers:** Enrich `about-observatory-behind` & `front` with stars, observatory skyline domes, and subtle animated doodle stickers (cute companion, tiny UFO, alien, shooting star) anchored cleanly along corners/margins without cluttering text.
- **Replace `astrolens-cockpit.png` Polaroid with Real Photos (`portfolio-inputs/`):** Use `portrait-main.jpg`, `mountain-ridge-action.jpg`, `snow-peaks-goggles-bw.jpg`, `waterfall-bw.jpg`, `night-skyline-bridge-bw.jpg` in a responsive angled taped polaroid collage (zero cropped UI charts pretending to be selfies!).

======================================================================
7. PLAY / CREATIVE LAB PAGE: `IDEAS` TEMPLATES, LIKENESS CHECK & `SAVE`
======================================================================
- **Upgrade Play Header Illustration:** Replace the sparse blank stanchion frame with an atmospheric Elaine-style studio drafting desk, hand-lettered constellation sign, hanging planet mobile, pencil jar, and subtle twinkling doodle sparks.
- **Upgrade `ORBITAL SKETCHBOOK` (`perfect-freehand`):**
  1. Keep Freehand mode clean by default (`0` barriers to start drawing).
  2. Add **`IDEAS`** button/bar with **6 traceable doodle templates** (`Space Shuttle`, `Mars Rover`, `Observatory Dome`, `UFO`, `Saturn`, `Cute Companion`), each toggleable as a faint translucent `#DFB6C6` guide on the grid canvas + small reference preview card.
  3. Add **`CHECK SCORE`** button (visible when a template is active) computing deterministic **pixel Grid-IoU + dilated contour overlap (0–100% likeness)** against an offscreen raster of the chosen reference SVG/template, displaying honest feedback (`"84% cosmic match — crisp rings!"`).
  4. Add **`SAVE PNG`** button exporting crisp high-DPI archival card PNG (`paper #FBF8F6` + wine `#810036` strokes + subtle `drawn on mahi's orbital pad` footer mark).
- **Clean Up Lab Gallery Below:**
  - **REMOVE the `"Experiments in Code & Pigment"` section title** completely.
  - **REMOVE duplicate `Code&Paint`** card — keep **`Code&Colors`** ONLY (`https://code-colors.vercel.app`, backed by verified media in `portfolio-inputs/project-media/creative-lab/code-colors/`), framed cohesively with genuine systems experiments (`LYRA`, `AirLens`).

======================================================================
8. RECRUITER MODE & VERIFIED REPO FACTS (NO FAKE NUMBERS!)
======================================================================
- **Eliminate Blank Right-Side Space in Recruiter Mode (`global.css` + `Layout.tsx`):** Use a sharp **2-column structured editorial brief layout** (`Quick Brief + Availability + Skills Stack + Live IST Telemetry` cleanly balanced beside links, education & experience), tight modular project rows with key architecture highlights, and a clean placeholder badge for `resume.pdf` until uploaded.
- **Inspect & Verify Real Project Data Before Printing Claims:** Check `mahik504` repos (`AstroVerse`, `XplainAI`, `orchestra-workflow`, `limitless-claude`, `Code-Colors`) and local repos in `C:\Users\Asus\Projects\` (`XplainAI`, `OmniRoute`, etc.) for accurate verified stack, test counts, versions, and architecture facts (`AstroVerse` credits Shruti Srivastava & Taher Babat + distinguishes single-CPU latency from pending catalog benchmark; never fabricate percentages).

======================================================================
9. MANDATORY VERIFICATION BEFORE FINISHING
======================================================================
1. Run `npm run build` / TypeScript check with **zero errors**.
2. Inspect rendered live pages in a headless browser / Playwright across `1440×900` AND `390×844` mobile (`index.html`, `#work`, `about.html`, `play.html`, Recruiter Mode, `how-i-built-this.html`, and case studies), capturing real screenshots of every updated panel, stamped `MISSION 007` ticket, footer full-width rover loop, flipped About sketchbook spreads, and Play `IDEAS` + likeness score + `SAVE PNG`!
3. Confirm ZERO Elaine Yu mentions, ZERO white edge halos on transparent PNGs, ZERO diagram/caption collisions, ZERO console errors.
```

---

## Step 3: Expected Target Likeness After Applying v3
- Applying Step 2 cleanly upgrades every single surface where v2 fell short (`21–45%` -> target **`92%+` editorial alignment** while uniquely belonging to **Mahaveer Singh Gehlot (`Mahi`)**).
- For final archival production inside `C:\Users\Asus\Projects\mahi-portfolio`, run Phase 0 → Phase 8 in a clean workspace session with Antigravity + Codex CLI once satisfied with these visuals and copy choices.
