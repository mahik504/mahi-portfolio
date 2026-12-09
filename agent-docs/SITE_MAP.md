# SITE_MAP.md — Routes, Navigation & Page Architecture

## Top Navigation Stops (4 Stops)
1. **`home`** (`/`) — Top hero (`#home`: Mission Pass + Launch Platform + Observation Bay)
2. **`work`** (`/#work`) — Selected Work (`STOP 01`: 4 flagship missions + `How I built this` feature card)
3. **`about`** (`/about.html`) — Personal bio, education/community, 3-layer observatory sketchbook parallax, interests, photos, links (`STOP 02`)
4. **`play`** (`/play.html`) — Interactive Lab & Sketchbook Doodle Pad (`STOP 03`: `perfect-freehand` canvas + Code&Paint / Code&Colors / LYRA / AirLens creative showcase)

## Complete Vite MPA Entry Points (`vite.config.js`)
| Entry | URL Path | Role | Vertical Track Nav? |
|---|---|---|---|
| `index.html` | `/` | Home + Hero + Selected Work + Footer | No |
| `about.html` | `/about.html` | Identity, observatory story link, real photos, 5 interests, parallax sketchbook | No |
| `play.html` | `/play.html` | Interactive doodle canvas + Creative Lab gallery (Code&Paint, Code&Colors, etc.) | No |
| `about-the-orbit.html` | `/about-the-orbit.html` | Why the Orbital Observatory & systems craft (paired essay like `about-the-trains.html`) | No |
| `how-i-built-this.html` | `/how-i-built-this.html` | Behind-the-scenes build log: dual-agent workflow, Orchestra 5.5.0, hand-drawn layers, GitHub graph | Yes (`#cs-track-fill`) |
| `work/astroverse.html` | `/work/astroverse.html` | Flagship Case Study 01 — AstroVerse / AstroLens (`EvoMoE`) | Yes |
| `work/xplainai.html` | `/work/xplainai.html` | Flagship Case Study 02 — XplainAI (Epistemic Research OS) | Yes |
| `work/orchestra-workflow.html` | `/work/orchestra-workflow.html` | Flagship Case Study 03 — Orchestra Workflow v5.5.0 | Yes |
| `work/limitless-claude.html` | `/work/limitless-claude.html` | Flagship Case Study 04 — Limitless Claude v8.5.0 | Yes |
| `404.html` | `/404.html` | Custom wrong-orbit / off-course page + quick return links | No |
| `public/resume.pdf` | `/resume.pdf` | Direct downloadable/viewable resume PDF | — |

## Shared Shell Components Across Pages
- **Top `#main-nav`**: 4-stop orbital line + dynamic `--progress` width (`sessionStorage` instant paint + `IntersectionObserver` scroll spy on Home).
- **Mobile `.sidebar-toggle` + `.sidebar-scrim`**: Accessible drawer below `900px` (Escape key, scrim click, resize reset).
- **Left `.left-col` Sidebar**: Avatar (`explorer-avatar` + rotating speech bubbles), Display Serif Name, Quote, 3 Verified Facts, Looping Sidebar Explorer (`observatory-skyline` + `explorer-walking`), Recruiter Mode toggle (Home) or direct links/email (subpages).
- **Custom Cursor**: Loaded ONLY on `(hover: hover) and (pointer: fine)` — dot + lagging ring + contextual work-card pill (`view mission →`) + custom Mission Stamp cursor over `#panel-ticket`.
- **Footer (`index.html` & `about.html`)**: End-of-orbit white-ink illustration on `#560024` deep burgundy, interactive rover/companion with bubble lines, identity, playlist link (if supplied), social SVG icons, resume link, and copyright.
