# DESIGN.md — The Orbital Observatory Visual Contract

> Single authoritative visual & layout design contract for Antigravity and Codex.
> Grounded in measured reference geometry (`agent-docs/REFERENCE_RECON.md`), customized to Mahi's `#810036` primary palette and Orbital Observatory world.

---

## 1. Visual Thesis & Identity
A quiet, tactile, hand-drawn scientific field journal & orbital mission log — matching the exact bento discipline, generous negative space, crisp single-ink line art, and playful delight of the reference without borrowing a single pixel, story detail, or label.

**Banned Anti-Patterns:**
- Generic dark-mode neon space dashboards, glowing gradients, purple glassmorphism, random twinkling particle fields, decorative Three.js globe wallpapers, emojis as primary UI icons, fake browser chrome covering real project screenshots, invented stats/testimonials, or desktop-only mobile blocks.

---

## 2. Canonical Colour Tokens (`src/css/tokens.css`)

```css
:root {
  /* Primary Brand & Surface Accents */
  --brand:         #810036; /* Main outer backdrop, primary line-art ink, borders */
  --brand-dark:    #560024; /* Footer strip, .site-footer background, pressed states */
  --brand-bright:  #A6144F; /* Hover accents, active badges, interactive highlights */
  --brand-soft:    #DFB6C6; /* Secondary line-art hatching / window tinting */
  --brand-wash:    #F6E9EE; /* Subtle pill fills, tag washes, hover tint */

  /* Paper & Typography Ink */
  --paper:         #FBF8F6; /* Warm archival paper alternative / inner cream */
  --surface:       #FFFFFF; /* Crisp hero bento panels, work cards, ticket stock, bubbles */
  --ink:           #221319; /* High-contrast plum-graphite body & headline ink on white/paper */
  --ink-muted:     #6E5660; /* Secondary metadata, timestamps, muted tags */

  /* Rare State & Instrument Accents */
  --stamp:         #0B6E63; /* Deep teal reserved ONLY for stamped/launched state & splatter (~6.1:1 on white) */
  --accent-brass:  #B58338; /* Rare brass micro-dot / instrument seal ONLY (never small body text) */

  /* Alpha Tokens */
  --white-08: rgba(255, 255, 255, 0.08);
  --white-12: rgba(255, 255, 255, 0.12);
  --white-18: rgba(255, 255, 255, 0.18);
  --white-22: rgba(255, 255, 255, 0.22);
  --white-35: rgba(255, 255, 255, 0.35);
  --white-50: rgba(255, 255, 255, 0.50);
  --white-65: rgba(255, 255, 255, 0.65);
  --white-85: rgba(255, 255, 255, 0.85);
  --brand-12: rgba(129, 0, 54, 0.12);
  --brand-22: rgba(129, 0, 54, 0.22);
  --brand-45: rgba(129, 0, 54, 0.45);
  --brand-60: rgba(129, 0, 54, 0.60);
  --ink-12:   rgba(34, 19, 25, 0.12);

  /* Typography */
  --font-display: "Noto Serif JP", Georgia, serif;
  --font-mono:    "Space Mono", ui-monospace, Consolas, monospace;
  --font-hand:    "Caveat", cursive;
}
```

### Contrast Verification Notes
- `#810036` on `#FFFFFF` = `~10.57:1` (passes AAA).
- `#810036` on `#FBF8F6` = `~10.00:1` (passes AAA).
- `#221319` on `#FFFFFF` = `~16.2:1` (passes AAA).
- `#0B6E63` on `#FFFFFF` = `~6.13:1` (passes AA).
- `#B58338` on `#FFFFFF` = `~3.35:1` -> **ONLY** for `6px` live indicator dot or non-text vector accents, never text!
- `#FFFFFF` and `rgba(255,255,255,0.85)` on `#810036` -> crisp high contrast; never put dark rose text directly on `#810036`.

---

## 3. Desktop & Responsive Geometry (Measured Proportions)

- **Top Navigation (`#main-nav`)**: Full-width, `height: ~79px` (`padding: 30px 0 10px`), 4 evenly distributed stops (`home`, `work`, `about`, `play`), `18px` circular dots on a `1.5px` horizontal line with white progress fill.
- **Main Shell (`.page-body`)**: `grid-template-columns: 200px 1fr` on `>900px` (`height: calc(100vh - 79px); overflow: hidden;`).
- **Fixed Identity Sidebar (`.left-col`)**: `width: 200px; padding: 28px 16px 24px 28px;` containing:
  - `64px`/`72px` hand-drawn portrait avatar + speech bubble trigger
  - `40px` `Noto Serif JP` light name (`Mahaveer.` or `Mahi.` — pending `INTAKE.md`)
  - Short quote caption + 3 verified bold-handle facts (`@MIT-WPU`, `@CSI MIT-WPU`, `OPEN SOURCE`)
  - `.sidebar-walk` (`140px` tall): seamless `2400×360` observatory skyline scrolling behind `800×600` walking explorer loop
  - `#recruiter-toggle` (`RECRUITER MODE`) anchored at bottom on `index.html` (contact summary on subpages)
- **Hero Panels (`.panels` inside `.right-scroll`)**:
  - Desktop fills the remaining viewport height (`height: 100%; display: flex; flex-direction: column; gap: 14px; padding: 20px 40px 36px 12px;`) so all 3 panels sit cleanly above the fold at `1440×900`!
  - `.row-top` (`flex: 1; min-height: 0;`): `grid-template-columns: 0.85fr 1fr; gap: 10px;` (`~540×429px` left ticket panel, `~635×429px` right observatory platform panel at `1440×900`).
  - `.panel-bottom` (`flex: 0.75; min-height: 0;`): `~1185×322px` wide observation bay window at `1440×900`.
  - All panels: `background: var(--surface); border-radius: 6px; overflow: hidden;`.
- **Selected Work (`#work`)**:
  - `grid-template-columns: 200px 1fr; padding: 48px 44px 0;`
  - Left column: `STOP 01` + `Selected Work.` (`40px` light serif)
  - Right grid (`.work-grid-equal`): `grid-template-columns: repeat(2, 1fr); gap: 14px;` — **4 flagship cards (`2×2`)** + **1 full-span (`grid-column: 1 / -1; aspect-ratio: 21/8`) "How I built this" card**.
- **Case Study & Journal Pages**: `grid-template-columns: 200px 56px 1fr;` adding the sticky `56px` vertical orbital section track between sidebar and `.right-scroll`.
- **Responsive (`<=900px`)**:
  - `html, body` return to natural document scroll; `#main-nav` fixes to `top: 0`; `.sidebar-toggle` (`38×38px`) toggles `.left-col` off-canvas drawer (`min(78vw, 300px)`) with `.sidebar-scrim`.
  - `.row-top` and `.work-grid-equal` collapse cleanly to `1fr`.
  - `.panel-platform` sets `aspect-ratio: 4 / 3` so figure hotspots remain aligned; `.panel-bottom` sets `aspect-ratio: 4 / 1.8` to avoid top/bottom dead canvas gaps.
  - Custom cursor and hover-only reveal listeners stay disabled when `!window.matchMedia('(hover: hover) and (pointer: fine)').matches`.
