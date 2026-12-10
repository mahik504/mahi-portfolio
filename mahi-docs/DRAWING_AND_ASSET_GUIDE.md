# DRAWING_AND_ASSET_GUIDE.md — Complete Asset Production & Prompt Bible

> **Goal:** Reproduce the EXACT hand-drawn editorial craft, line weight, generous whitespace, layered parallax depth, and interactive magic of our layout reference—100% original to Mahi in **`#810036`** (Deep Wine Magenta) on **`#FFFFFF` / `#FBF8F6`** archival paper.

---

## 1. Visual Style Lock (CRITICAL — True Doodle Ink vs Semi-Realistic Manga!)
> **Lesson from v2 inspection:** Do **NOT** generate detailed semi-realistic anatomical portraits, fine cheek cross-hatching, or thin wireframes on blank white rectangles. Our reference shines because every character, prop, and backdrop uses **bold, warm, whimsical flat-fill doodle ink**!

Every drawing across the entire portfolio MUST follow these 7 rules:
1. **Single-Ink Doodle Linework + Solid Ink Fills:** Every light-panel illustration uses **pure black `#000000` outer contours + SOLID `#000000` hair/shadow accent fills on `#FFFFFF`** during generation, then gets batch-tinted into exact transparent **`#810036`** using `py -3 scripts/tint_lineart.py`! *(Exception: Footer scenes sit on `#560024` deep burgundy, so footer ink is `#FFFFFF`.)*
2. **Expressive Minimalist Doodle Character Style (ZERO Realism):** Think whimsical sketchbook cartoon / Procreate doodle — slightly rounded friendly proportions, **solid filled wine-magenta hair**, simple dot/oval eyes, minimal nose/smile curve, **3–5 bold clothing folds max**, zero realistic cheekbone shading or anime cross-hatching!
3. **High-Contrast Filled Backdrop Windows (`orbit-strip` & `how-built`):** Never leave observation-bay windows or process cards as 85% empty blank white! Fill `orbit-strip.webp` with rich **solid `#810036` deep space + crisp `#FFFFFF` cutout stars, observatory domes, satellites, and city lights** so panes pop richly through the transparent windows (mirroring the deep filled sky/clouds of `how-i-built-this`).
4. **Opaque Interior Body Fills + Clean Alpha Outer Edges:** Keep `#FFFFFF` opaque fill inside foreground character silhouettes, shuttles, gantries, and pillars so overlapping background layers never bleed through transparent torso lines. Trim outer edge fringes cleanly (`rembg` + clean feather/threshold, zero white jagged halos!).
5. **Zero Embedded AI Text (except clean typography vectors):** Keep live text in HTML/CSS/Inkscape SVG. Update mission stamp from `001` to **`MISSION 007 · AGENT 007`**.
6. **Character First (`portrait-main.jpg` & `portrait-evening-shirt.jpg`):** Reference Mahi's real messy wavy hair silhouette & style — NO invented glasses!
7. **Layered Parallax Separation:** Keep `observatory-platform-bg.png` skybay transparent (`z-index: 2` pillar in front of `z-index: 1` shuttle) and all 4 `observation-bay-bg.png` viewport panes transparent over `orbit-strip.webp`.

---

## 2. Three Ways You Can Create Each Asset (Pick Any!)
- **Method A (100% Hand-Drawn — Best Authenticity):** Draw in **Krita** (installed free on Windows) on `4000×3000` named layers, export each layer as transparent PNG, use Krita's Animation Timeline + Onion Skin for the 5-frame walk cycle! Use **Inkscape** for crisp SVG stamp & icons.
- **Method B (Antigravity `image-generator` / ChatGPT Plus Concept -> Krita Polish):** Paste the exact prompts in **Section 4** below into Antigravity (ask Hydrogen to run the `image-generator` subagent!) OR ChatGPT Image Gen, save outputs into `portfolio-inputs/illustrations/`, isolate layers/cutouts in Krita, and run `py -3 scripts/tint_lineart.py`!
- **Method C (Local RTX 4060 Pipeline — Zero Credits):** Run ComfyUI / Krita AI Diffusion locally with Lineart ControlNet + `rembg` to keep consistent line weight across all poses.

---

## 3. Master Style Prompt Prefix (Prepend to Every AI Illustration Prompt)

Copy and prepend this exact block before every scene/character prompt below:

```text
Minimalist whimsical hand-drawn Procreate-style editorial ink doodle, bold pure #000000 thick-thin rounded pen outlines on flat #FFFFFF white background, SOLID black filled hair mass (matching #810036 ink lock), simplified cute charismatic character proportions (minimal dot eyes, clean expressive silhouette, 3-5 bold clothing folds max), flat opaque white interior fills, sparse architectural line detail. NO semi-realistic anime shading, NO realistic anatomical cross-hatching on faces, NO gray gradients, NO photorealism, NO 3D render, NO embedded text or watermarks.
```

---

## 4. Complete Asset-by-Asset Prompts & Exact Specs (incl. Nano Banana 3)

### Step 1: Explorer Character Turnaround Sheet (DO THIS FIRST!)
- **Reference Photos:** `portfolio-inputs/identity/portrait-main.jpg` & `portrait-evening-shirt.jpg`
- **Target outputs:** `explorer-avatar.png` (`585×545`), `explorer-standing.png` (`4000×3000`), `explorer-shadow.png` (`4000×3000`), `explorer-seated.png` (`4000×3000`), `explorer-peeking.png` (`275×284`) — all clean alpha with zero white edge halos!
- **Prompt:**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
Simple charming editorial doodle character sheet of the young Indian man from the attached photo (messy wavy textured dark hair drawn as a SOLID pure black filled silhouette, friendly confident minimal face without glasses, clean open-collar overshirt / streetwear jacket and relaxed trousers). Show 4 simple whimsical full-body poses matching Procreate flat-ink doodle aesthetics on pure #FFFFFF: (1) cute round chest-up profile avatar, (2) rear back-facing standing view looking out at a launch bay, (3) relaxed seated pose sketching in a field notebook, (4) playful chin-resting peeking doodle over a paper edge. Zero realistic hatching on skin, bold clean ink lines only.
```

### Step 2: 8-Frame Seamless Walk Cycle (`explorer-walking.webp` — `800×600`, <= 60KB + Static Fallback)
- **Fix over v2:** Request **8 sequential aligned poses** (`left contact, down, passing, up, right contact, down, passing, up`) in fixed registered frames — do NOT auto-crop each frame to a different scale (`assemble_walk.py --preserve-registration`). Solid `#810036` hair fill + opaque `#FFFFFF` interior (`tint_lineart.py --opaque-interior`)! Keep a static fallback so `prefers-reduced-motion` never animates.
- **Prompt:**
```text
[PREPEND MASTER STYLE PROMPT PREFIX]
5-frame side-profile cute minimalist doodle walk cycle sprite sheet aligned in one strict horizontal row on solid #FFFFFF background, matching the approved flat-ink doodle character (SOLID black hair, solid opaque white jacket/pants, rounded sneakers). Sequence: contact-A, down-squash, passing, up-rebound, contact-B. Identical scale, shared floor Y baseline, identical head silhouette across every frame so looping is seamless and bouncy. No floor line, no frame boxes.
```

### Step 3: Hero Top-Right — Observatory Launch Platform (`4000×3000` Family)
- **File A — `observatory-platform-bg.png` (`4000×3000`):** Bold simplified architectural gantry pillar (left), clean waist-high observatory railings, mission notice board (`AGENT 007` silhouette doodle icon, NO garbled AI text), calm empty sky/bay cut to true transparency so shuttle glides smoothly behind pillar (`z-index: 1` behind `z-index: 2`).
- **File B — `research-shuttle-layer.png` (`4000×3000` transparent):** Stylized `MISSION 007` orbital research shuttle with bold clean contour outlines, porthole windows, solid ink stripe accents, docking fin — joyful sketchbook craft rather than CAD blueprint clutter.

### Step 4: Hero Bottom — Observation Bay Interior + HIGH-CONTRAST Orbit Strip
- **File A — `observation-bay-bg.png` (`4000×3000` transparent panes):** Bold charming doodle interior with cozy curved bench seat, ceiling grab handles, pinned field sketch (`MISSION 007` motif), and 4 clean cut-out transparent panoramic windows.
- **File B — `orbit-strip.webp` (`4000×676` seamless horizontal loop — HIGH CONTRAST `deep #810036` backdrop!):**
```text
Seamless tileable horizontal space & observatory panorama strip (6:1 ratio): rich SOLID pure black sky fill (will tint to deep #810036 wine backdrop) with crisp pure WHITE cutout stars, twinkling constellations, distant observatory domes on a curved planetary horizon ridge, miniature orbiting satellite, crescent moon, and a tiny UFO Easter egg. High contrast inverse ink-cut style so the view outside the transparent Observation Bay windows feels rich, moody, and unmistakable like a night train passing lit city blocks. Seamless left/right loop, zero text.
```

### Step 5: Mission Pass Hand, Large Tactile Stamp Cursor & `MISSION 007` Seal
- **`stamp-cursor.png` (`~600×500` transparent -> rendered at `128×128px`, NOT tiny `44px`!):** Bold flat-fill doodle wooden rubber stamp angled dynamically, thick `#810036` contours + crisp white highlight sheen so hovering `#panel-ticket` feels unmistakably physical!
- **`mission-stamp-art.svg` / `png`:** Clean vector circular seal in teal (`#0B6E63`) reading `MISSION 007 · AGENT MAHIK · ORBITAL OBSERVATORY` with tiny orbital ring + star emblem.
- **Keep Ticket Card Airy:** Clean large handwritten `"CLICK TO STAMP"` above ticket, subtle `"MISSION 007 · PUNE → ORBIT"` fields, minimal non-intrusive bottom pill AFTER stamping!

### Step 6: High-Contrast Work Cards (`Orchestra`, `Limitless`, `How I Built`), Interactive About & Play Assets
- **Cards `03 (Orchestra)` & `04 (Limitless)` (`Nano Banana 3` Editorial Scenes — NO white-on-white clipping wireframes!):** Generate rich high-contrast illustrated feature cards (e.g. deep burgundy `#4B0825` / warm rose-tinted studio scenes showing an stylized operator deck, multi-agent constellation, or skewed terminal HUD with crystal-clear legible graphics centered away from top-right badge & bottom-left `.work-panel__caption` box).
- **`how-built-thumb.png` (`2100×800` full-bleed `21:8`, NO dead 60% white void on left!):** Bold saturated `#810036` space-observatory window scene on the left/center filled with puffy white doodle clouds, twinkling stars, hanging Saturn mobile, and Mahi doodle sketching on the right with a desk lamp & mug — leaving calm atmospheric backdrop behind the bottom-left white caption card!
- **Footer Full-Width Rover Animation Set:**
  - `footer-observatory.png` (`1497×640` white ink `#FFFFFF` on transparent `#560024`)
  - `companion-rover.png` + `rover-obstacle.png` (white ink cute Mars Rover with rolling wheels & antenna + jagged little crater/space-rock obstacle so JS/GSAP animates the rover driving full viewport width left→right, bumping rock with `"!?"` spark & hop, recovering, zooming off right edge, wrapping endlessly!).
- **About Page Assets (`1–4` Interactive Sketchbook Spreads + Rich Parallax + Easter Eggs):**
  - Upgrade `about-observatory-behind.png` + `about-observatory-front.png` with distant buildings, dome silhouettes, and scattered stars so the scene matches the platform density.
  - Individual clean PNG spreads/spot doodles for the **4-page flippable sketchbook** (`01 Origins`, `02 Systems & ML`, `03 Gym / Rides / Gaming`, `04 Spartan Mindset`).
  - Curated micro-stickers in `#810036` ink (`tiny alien`, `UFO`, `ringed planet`, `shooting star`, `coffee cup`, `tiny cat/rover`).
- **Play Page Header + 6 Reference Doodle Templates (`IDEAS`):**
  - Rich header drafting scene (`observatory easel, hanging constellation banner, scattered pencils, UFO mobile, coffee cup`).
  - **6 clean single-color SVG/PNG doodle guide templates** for the canvas **`IDEAS`** drawer (`Space Shuttle`, `Mars Rover`, `Observatory Dome`, `UFO`, `Saturn`, `Cute Alien`).

---

## 5. 5-Layer Art Contract & Safe Ink Pipeline
Maintain **5 conceptual master layers** for complex scenes (`INK`, `FILL`, `CUTOUT`, `SHADOW`, `ANNOTATIONS`):
- **`scripts/tint_lineart.py` Warning:** Default luminance-to-alpha removes *all* white pixels (both exterior canvas and interior white clothing/walls). Pass **`--opaque-interior`** for closed characters/shuttles/gantry columns so enclosed white fills stay solid `#FFFFFF` behind `#810036` strokes while the outside turns transparent! Or paint your `FILL` mask cleanly in Krita behind tinted `INK`. Always keep `CUTOUT` panes (Observation Bay windows, Platform sky corridor) explicitly transparent.
```powershell
# Tint isolated linework + automatically keep enclosed white body/wall fills opaque #FFFFFF:
.\.venv\Scripts\python.exe scripts/tint_lineart.py --input portfolio-inputs/illustrations/character-sheet/raw.png --output portfolio-inputs/illustrations/character-sheet/explorer-standing.png --ink "#810036" --opaque-interior

# Tint footer white-ink parts (#FFFFFF) for #560024 dark burgundy:
.\.venv\Scripts\python.exe scripts/tint_lineart.py --input portfolio-inputs/illustrations/footer-and-404/footer-raw.png --output portfolio-inputs/illustrations/footer-and-404/footer-observatory.png --ink "#FFFFFF"

# Assemble uniform-scale walk cycle without frame height jitter:
.\.venv\Scripts\python.exe scripts/assemble_walk.py --input-dir portfolio-inputs/illustrations/sidebar-walk --out-webp public/assets/character/explorer-walking.webp --preserve-registration

# Verify pixel sizes & alpha channels:
npm run assets:inspect portfolio-inputs
```
