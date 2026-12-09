# DRAWING_AND_ASSET_GUIDE.md — Complete Asset Production & Prompt Bible

> **Goal:** Reproduce the EXACT hand-drawn editorial craft, line weight, generous whitespace, layered parallax depth, and interactive magic of our layout reference—100% original to Mahi in **`#810036`** (Deep Wine Magenta) on **`#FFFFFF` / `#FBF8F6`** archival paper.

---

## 1. Visual Style Lock (Never Deviate!)
Every drawing across the entire portfolio MUST follow these 6 rules so nothing looks like mismatched AI clipart:
1. **Single-Ink Fountain-Pen Linework:** Every hero/sidebar/about/doodle illustration uses **pure black `#000000` pen strokes on pure `#FFFFFF` background** during generation/drawing, then gets batch-tinted into exact transparent **`#810036`** using `py -3 scripts/tint_lineart.py`! *(Exception: Footer scenes sit directly on dark `#560024` burgundy, so footer ink is pure crisp `#FFFFFF`!)*
2. **Exact Pen Weight & Shading:** Clean monoline rounded fountain-pen strokes (~`7–9px` outer silhouettes, `3–5px` interior details on `4000×3000` canvas) with **sparse 45-degree ink hatching** only along edges/undersides. Zero gradients, zero glowing neon, zero photorealism, zero 3D renders.
3. **Generous Calm Negative Space:** Leave `40–60%` open white space on hero scenes so the illustration breathes and caption boxes sit cleanly without colliding with lines.
4. **Zero Embedded AI Text:** NEVER let an image generator spell words on signs, tickets, or arrows (except if you handwrite your own `click-to-launch.png` or typeset vector SVGs in Inkscape!). Keep text live in HTML/CSS/SVG.
5. **Character First (One Consistent Explorer):** Generate/draw your **Explorer Character Turnaround Sheet** FIRST from your real photo, approve it, and use it as the visual reference for EVERY pose (`avatar`, `standing`, `shadow`, `seated`, `5-frame walk`, `peeking`).
6. **Layered Separation (Never Flatten Parallax!):**
   - `observatory-platform-bg.png` (`4000×3000`): Foreground observatory gantry/railing/column OPAQUE, sky & dock bay **TRANSPARENT** so the shuttle can glide **BEHIND** the pillar (`z-index: 1` behind `z-index: 2`)!
   - `observation-bay-bg.png` (`4000×3000`): Walls, console, seat, rails OPAQUE; viewport **windows cut out TRANSPARENT** so `orbit-strip.webp` scrolls continuously behind the glass!

---

## 2. Three Ways You Can Create Each Asset (Pick Any!)
- **Method A (100% Hand-Drawn — Best Authenticity):** Draw in **Krita** (installed free on Windows) on `4000×3000` named layers, export each layer as transparent PNG, use Krita's Animation Timeline + Onion Skin for the 5-frame walk cycle! Use **Inkscape** for crisp SVG stamp & icons.
- **Method B (Antigravity `image-generator` / ChatGPT Plus Concept -> Krita Polish):** Paste the exact prompts in **Section 4** below into Antigravity (ask Hydrogen to run the `image-generator` subagent!) OR ChatGPT Image Gen, save outputs into `portfolio-inputs/illustrations/`, isolate layers/cutouts in Krita, and run `py -3 scripts/tint_lineart.py`!
- **Method C (Local RTX 4060 Pipeline — Zero Credits):** Run ComfyUI / Krita AI Diffusion locally with Lineart ControlNet + `rembg` to keep consistent line weight across all poses.

---

## 3. Master Style Prompt Prefix (Prepend to Every AI Illustration Prompt)

Copy and prepend this exact block before every scene/character prompt below:

```text
Minimalist hand-drawn editorial fountain-pen ink illustration, pure black #000000 monoline strokes on a solid flat #FFFFFF pure white background, clean rounded pen nib line weight (medium-fine architectural ink), subtle restrained 45-degree diagonal hatching only for minimal shadow edges, generous calm white negative space, flat 2D archival sketchbook style, no color fills, no gray gradients, no neon, no glow, no watercolor wash, no photorealism, no 3D shading, no embedded text or watermarks.
```

---

## 4. Complete Asset-by-Asset Prompts & Exact Specs

### Step 1: Explorer Character Turnaround Sheet (DO THIS FIRST!)
- **Target outputs:** `portfolio-inputs/illustrations/character-sheet/` -> later exported to:
  - `explorer-avatar.png` (`585×545` transparent)
  - `explorer-standing.png` (`4000×3000` transparent, placed center-left-middle matching platform scale!)
  - `explorer-shadow.png` (`4000×3000` transparent, hatched floor shadow right beneath feet)
  - `explorer-seated.png` (`4000×3000` transparent, seated at observation bay)
  - `explorer-peeking.png` (`275×284` transparent)
- **Prompt (Attach your sharp portrait photo!):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Character turnaround sheet of the young Indian man from the attached reference photo, drawn as a charming simplified editorial ink-sketch character: exact hair silhouette and facial likeness from photo, dressed in a clean relaxed minimalist jacket/overshirt and straight trousers. Show 4 clear separate full-body poses side by side on solid #FFFFFF white background: (1) front head-and-shoulders bust icon, (2) rear back-facing standing view looking ahead with hands relaxed, (3) 3/4 seated pose on a simple bench looking thoughtfully ahead, (4) cute small peeking pose resting chin over a horizontal edge. Keep crisp pure black lines only, simple expressive minimalism, no background clutter.
```

### Step 2: 5-Frame Walk Cycle (`explorer-walking.webp` — `800×600`)
- **Target:** `portfolio-inputs/illustrations/sidebar-walk/` (5 separate aligned PNG frames -> Agent assembles `800×600` transparent animated WebP at `8–10 fps`).
- **Prompt (Attach approved Character Turnaround!):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Clean 5-frame side-profile walking animation sprite sheet in a single horizontal row on solid #FFFFFF white background, matching the exact character design and outfit from the attached character turnaround sheet. Five sequential frames walking right: contact, down, passing, up, opposite contact. Identical character height, proportions, head level, and ground baseline across all 5 frames. Inside the character's jacket/trousers keep solid opaque white fill enclosed by crisp black ink outlines so the character stays solid against dark backgrounds; NO floor ground line, NO text, NO frame boxes.
```

### Step 3: Hero Top-Right — Observatory Launch Platform (`4000×3000` Family)
- **File A — `observatory-platform-bg.png` (`4000×3000`):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Wide architectural side-3/4 view of a quiet high-altitude orbital research observatory platform / launch deck. On the left third, draw one tall structural steel-and-concrete gantry support pillar rising top to bottom with a small hanging directional icon plaque (blank sign, NO letters). Across the middle-left to right, draw clean minimalist deck safety railings, one low equipment crate/bench, and clean deck edge overlooking an open launch bay. Keep the entire upper-middle and right sky/bay area completely clean flat #FFFFFF white empty space (45%+ open white canvas) so a shuttle can glide in from the right behind the left gantry pillar. Crisp architectural perspective, exact pen weight.
```
  *(Post-export step in Krita/Python: keep gantry pillar & deck railings filled solid `#FFFFFF` behind their `#810036` lines, and make the sky/bay region behind the railings **transparent alpha**!)*

- **File B — `research-shuttle-layer.png` (`4000×3000` transparent):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Isolated side-3/4 sleek compact scientific research shuttle / orbital transport craft seen from slightly above/level angle matching an observatory docking deck. Clean rectangular observation windows, subtle panel seams, docked thruster housing, nose cone angled slightly left-downward as if gliding into berth along the upper half of a horizontal deck. Isolated vehicle ONLY on flat #FFFFFF white background, NO station background, NO rails, NO sky, NO people, NO text.
```

### Step 4: Hero Bottom — Observation Bay Interior + Orbit Strip
- **File A — `observation-bay-bg.png` (`4000×3000` with transparent windows!):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Wide symmetric interior cross-section view inside a calm orbital research vessel / observation bay, aligned along the middle horizontal band of a 4:3 canvas. Features: wide curved cushioned bench seat in foreground, clean thin vertical structural ribs dividing 4 large panoramic rectangular observation windows across the back wall, subtle overhead handrail straps and ceiling ribs, small pinned field-note sheet on left bulkhead (blank, no words), compact instrument ledge. Keep interior bench/walls filled solid #FFFFFF white inside clean black outlines, and keep the glass panes of all 4 windows completely empty flat #FFFFFF white so they can be cut out cleanly to transparency for scrolling scenery behind them. No people inside.
```

- **File B — `orbit-strip.webp` (`4000×676` seamless horizontal loop):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Seamless infinitely tileable horizontal panoramic strip (very wide 6:1 aspect ratio) showing what is seen outside an orbital observatory window: distant curved planetary horizon line, low minimalist observatory radio dishes, tiny orbiting relay satellites, a quiet crescent moon silhouette, sparse crisp dots/stars, and clean astronomical coordinate tick marks. Left edge and right edge must align seamlessly with zero vertical cut. Light airy linework with generous breathing space so it never overpowers the foreground interior.
```

### Step 5: Mission Pass Hand, Instruction & Stamp
- **`ticket-hand.png` (`1425×1958` transparent):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Minimalist hand-drawn illustration of a male forearm sleeve cuff and relaxed hand entering from the lower-right corner, thumb and forefinger gently pinching the corner of an invisible rectangular paper pass tilted toward upper-left. Isolated hand ONLY on pure #FFFFFF white background — do NOT draw the ticket card itself, leave the space inside the fingers empty white.
```
- **`mission-stamp-art.png` (`3000×3000` transparent vector/SVG in Inkscape!):**
  - **Best built cleanly in Inkscape (not AI!)** so typography is razor-sharp: double distressed circular stamp border, outer curved text `ORBITAL OBSERVATORY · MISSION 001`, center minimalist telescope/orbit ring emblem + `MAHIK504 · PUNE`, converted via `scripts/tint_lineart.py --ink #0B6E63` (deep teal stamp ink!) or exported directly in `#0B6E63`.
- **`stamp-cursor.png` (`~600×400` transparent):**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Small angled top-3/4 illustration of a classic wooden-handle rubber stamp tilted ready to stamp down onto paper. Crisp ink outline with solid #FFFFFF opaque white body fill inside the outline, isolated on white background, no drop shadow.
```
- **`click-to-launch.png` (`1600×170` transparent):** Write `"click to launch!"` cleanly with your own hand or Caveat/ink brush in `#810036`!

### Step 6: Sidebar Skyline, About Parallax, Icons, Footer, 404 & Doodles
- **`observatory-skyline.png` (`2400×360` transparent, white/soft-rose strokes):** Seamless thin horizon strip of observatory domes, pine/Deccan hill silhouettes, radio masts, and power lines — tinted `#FFFFFF` (alpha ~`0.45–0.7`) to scroll behind `explorer-walking.webp` on the `#810036` sidebar!
- **`about-observatory-behind.png` (`2360×1640`), `about-shuttle-body.png` (`1394×421`), `about-observatory-front.png` (`2360×1640`):** 3-layer sketchbook vignette in the exact same `#810036` line style (observatory gantry/sky behind, horizontal shuttle profile moving on scroll in middle, foreground rail/beam cut-out in front).
- **`about-sketchbook.png` (`911×715`) & `about-popup.png` (`2360×1640`):** Open spiral/bound sketchbook spread with a framed blank panel on the right half (`left: 52%, top: 8%, width: 44%, height: 60%`) where the 3-layer parallax mounts!
- **5 About Icons (`400×340` each, white lines on transparent -> rendered `~28px` tall on About):**
  1. `icon-coding.png` — tiny terminal window / mechanical keyboard keycap
  2. `icon-cinema.png` — minimal film frame / vintage camera
  3. `icon-writing.png` — open pocket notebook + fountain pen
  4. `icon-music.png` — over-ear headphones / vinyl wave
  5. `icon-space.png` — ringed planet + small orbital arc
- **`footer-observatory.png` (`1497×640`) & `companion-rover.png` (`587×714`) — WHITE INK ON TRANSPARENT!**
  - Generate in black-on-white first using the Master Prefix, then run `py -3 scripts/tint_lineart.py --ink #FFFFFF` so crisp white ink lines sit directly on `#560024` deep burgundy!
  - Subject: quiet end-of-mission lunar/orbital landing pad with a small bench, beacon dish, and tiny empty sign frame (`OBS · END`), plus separate **Mini Rover (or Cat) Companion** (`companion-rover.png`) sitting beside the pad.
- **`404-observatory.png` (`1672×1316`)**: Explorer standing in front of an orbital airlock/caution barrier (`STOP 4...04`) looking puzzled at a floating star chart — no copied text baked inside!
- **Playful Mini Doodles (`doodle-peek.png`, `doodle-hint.png`, `doodle-divider-arrow.png`, `how-built-doodle.png`, `scrapped-cry.png`, `github-peek.png`, `favourite-illustration.png`)**: Individually drawn/generated small spot doodles of your exact explorer character!

---

## 5. One-Command Ink & Alpha Pipeline
Once you place clean black-on-white drawings inside `portfolio-inputs/illustrations/<category>/`:
```powershell
# Convert a single black-on-white drawing into transparent #810036 ink PNG:
py -3 scripts/tint_lineart.py --input portfolio-inputs/illustrations/hero-platform/raw.png --output portfolio-inputs/illustrations/hero-platform/observatory-platform-bg.png --ink "#810036"

# Convert white-ink footer art (#FFFFFF) for the #560024 dark burgundy footer:
py -3 scripts/tint_lineart.py --input portfolio-inputs/illustrations/footer-and-404/footer-raw.png --output portfolio-inputs/illustrations/footer-and-404/footer-observatory.png --ink "#FFFFFF"

# Verify pixel sizes & alpha channels across everything staged:
npm run assets:inspect portfolio-inputs
```
*(Note: Keep opaque interior `#FFFFFF` fills inside foreground silhouettes like `explorer-walking`, `observatory-platform-bg` pillars, and `observation-bay-bg` walls by painting a solid `#FFFFFF` layer behind the `#810036` linework in Krita—otherwise dark background layers show right through transparent lines!)*
