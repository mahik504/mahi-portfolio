# CONTENT_AUDIT.md — Fact Integrity Register (Observed / Inferred / Unknown)

> **Rule:** Never invent claims, dates, metrics, teammates, or employment history. Anything marked `UNKNOWN` stays `[[TODO]]` until Mahi confirms it in `mahi-docs/INTAKE.md`.

---

## 1. Personal Identity & Profile (`github.com/mahik504`)

| Field | Status | Verified Value / Source |
|---|---|---|
| Full Name | **OBSERVED** | Mahaveer Singh Gehlot (`mahik504/mahik504/README.md`) |
| Preferred Display / Short Name | **UNKNOWN** | Confirm: `"Mahaveer Gehlot."` vs `"Mahi."` vs `"Mahaveer."` in sidebar (`[[TODO]]`) |
| GitHub Handle & URL | **OBSERVED** | `mahik504` — `https://github.com/mahik504` |
| University & Degree | **OBSERVED** | Computer Science at MIT World Peace University (MIT-WPU), Pune (`B.Tech CSE, AI & Data Science`) |
| Current Year / Semester / Grad Year | **UNKNOWN** | Not specified in profile README (`[[TODO]]`) |
| Community / Campus Role | **OBSERVED / PARTIAL** | Technical Member, CSI MIT-WPU (mentioned in chat/kit); confirm exact dates & Techno Fest 2026 title (`[[TODO]]`) |
| LinkedIn | **OBSERVED** | `https://www.linkedin.com/in/mahaveer-singh-gehlot` (`mahik504` README button) |
| X (Twitter) | **OBSERVED** | `https://x.com/mahik504` (`mahik504` README button) |
| Instagram | **OBSERVED** | `https://www.instagram.com/__mahii._5/` (`mahik504` README button — confirm if public on portfolio) |
| Email | **OBSERVED** | `gehlot.mahisingh2006.102@gmail.com` (`mahik504` README button — confirm public use) |
| Resume PDF | **MISSING** | Needs latest PDF placed in `portfolio-inputs/identity/resume.pdf` (`[[TODO]]`) |
| Sharp Portrait Photo | **MISSING / PARTIAL** | `source-photo.jpg` in `mahik504` is atmospheric night motion-blur; need sharp portrait for About & character reference (`[[TODO]]`) |
| Spotify / Playlist Link | **UNKNOWN** | Optional for footer `"made with ♥, this playlist..."` & About (`[[TODO]]`) |

---

## 2. Flagship Projects (Homepage Selected Work — Curated Top 4)

### 01. AstroVerse / AstroLens (`github.com/mahik504/AstroVerse`)
- **OBSERVED:** Photometric TESS transit vetting engine (`EvoMoE`) + Next.js inspection client (`AstroLens`) + FastAPI service (`services/evonex-api`).
- **OBSERVED Authors/Credits:** Mahaveer Singh Gehlot, Shruti Srivastava, and Taher Babat (Department of Computer Engineering and Technology, MIT-WPU, Pune). **Must credit Shruti & Taher!**
- **OBSERVED Technical Specs (`docs/ARCHITECTURE.md` & `docs/Model_Card.md`):**
  - 3 Experts: Multi-scale 1D CNN (kernels 5, 11, 21; 1,040,321 params), Time-Series Transformer (100 patches × 20; 427,617 params), Physics MLP (12 TIC stellar columns).
  - Softmax gate returns expert weights alongside binary logits (`False Positive` vs `Confirmed Planet`).
  - Total trainable parameters: `1,485,605`.
  - Reported latency: Median `7.64 ms` per target (batch size 1, PyTorch 2.12.1 CPU, 100 calls after 20 warm-ups).
  - Data pipeline: PDCSAP flux median normalization, Savitzky-Golay detrending (window 151), 5σ clipping, BLS period search (`0.5–20 days`), 2,000-point phase fold.
  - Reference library: 18 light curves (`demo/`: 3 archive-style, 15 synthetic; e.g., HD 209458 b at 15,246 ppm).
- **OBSERVED Limitation (MUST STATE HONESTLY):** `Model_Card.md` explicitly marks catalog-scale AUPRC, F1, and ECE as **"Pending Large-Scale Run"**. Never imply catalog-wide precision/recall was already evaluated.
- **UNKNOWN:** Mahi's exact split of work vs Shruti & Taher (`[[TODO]]`), live deployed demo URL if any (`[[TODO]]`).

### 02. XplainAI (`github.com/mahik504/XplainAI`)
- **OBSERVED:** Evidence-first epistemic research OS (`neural-navigator` monorepo `v3.5.0`), LangGraph multi-agent state machine, Evidence-Grounding Index (EGI 2.0), atomic claim decomposition, contradiction matrix, 2D ReactFlow DAG + 3D WebGL constellation, native MCP server, Redis Lua sliding-window circuit breakers.
- **OBSERVED GitHub Description:** *"Explainable research workspace from IIIT Pune hackathon finals. Claims, evidence chunks, and a 2D/3D graph you can inspect."*
- **CAUTION ON NUMBERS:** README badges state `165 Pytest | 82 Vitest` and `EGI 2.0 97.6%`. Do not repeat `97.6%` or test counts as verified production benchmarks unless we run the test suite & verify the exact evaluation dataset/context! Focus case study on architecture, claim grounding mechanism, and visual cockpit.
- **UNKNOWN:** Exact IIIT Pune hackathon name/year/award/team & Mahi's exact contribution (`[[TODO]]`).

### 03. Orchestra Workflow (`github.com/mahik504/orchestra-workflow`)
- **OBSERVED:** Control plane `v5.5.0` (commit `f13f17e`) for Cursor, Claude Code, Antigravity, Codex, and `jcode`. Separates capabilities (skills/MCPs/plugins/libraries), executors (agents), memory (private brain), and registries (`registries/design-resource-graph.json`: 33 capabilities, 42 domains).
- **OBSERVED Features:** `orchestra compile` deterministic keyword-length task classifier, 8-stage pipeline (`Discover -> Classify -> Research -> Synthesize -> Design System -> Human Gate -> Implement -> Visual QA -> Iterate`), honest `NOT_RUN` / `ABSENT` / `NOT_APPLICABLE` reporting, Go runtime (`go test -count=1 ./...`: README states 795 passed across 26 packages before/after edits), CI & Hygiene workflows.
- **OBSERVED Limitation:** README explicitly notes *"The paired eval was not run. `compare.go` stays disabled. The claim stays none."* — a great example of engineering honesty!
- **MEDIA GAP:** No real Orchestra UI screenshot in repo (`runtime/testdata/phase7-qa/desktop.png` is a coffee roastery test fixture, NOT Orchestra!). Needs a genuine CLI/doctor/compile capture or bespoke `#810036` orbital control-plane diagram.

### 04. Limitless Claude (`github.com/mahik504/limitless-claude`)
- **OBSERVED:** Autonomous multi-provider coding agent runtime `v8.5.0` (Node `>=22`, MIT) built over a local **OmniRoute** inference gateway (`http://127.0.0.1:20128`), providing priority routing combos, fallback cascading, 5-layer prompt engine, IDE/Claude Desktop 3p gateway integration, and `doctor` diagnostics.
- **CAUTION ON NUMBERS:** README claims `580+ models across 16 providers`, `sub-2s` / `1.2s–2.7s`, `97/97 tests`, `12/12 live verification`. Do not publish throughput/latency/model-count numbers without inspecting `test/` + `scripts/doctor.js` or framing them strictly as configured/observed local routing design rather than universal SLA guarantees.
- **MEDIA GAP:** Zero image assets in repository! Needs clean architecture/routing diagram + real redacted CLI `limitless doctor` / routing screenshot.

---

## 3. Creative Lab / Play Showcase Candidates
- **Code&Paint (`v5.0.0`)** & **Code&Colors (`v1.0.0`, live at `https://code-colors.vercel.app`)**: Visual generative coding & algorithmic painting studios (`HTML5 Canvas2D, WebGL 2, Three.js r160, 48 painting suites, FFT audio-reactive strokes`). Note: Code&Colors already uses Mahi's Porcelain × Cherry × Rose palette (`#FAF7F5`, `#A8173B`, `#70132F`, `#E9A0B0`, `#202024`)! Real `.webp` examples already synced to `portfolio-inputs/project-media/creative-lab/`.
- **LYRA (`github.com/mahik504/lyra`)**: Local-first personal AI operator with R3F crimson HUD orb & Obsidian Brain (clearly labeled *Working Prototype 1 / Local Operator*, not SaaS).
- **AirLens (`github.com/mahik504/AirLens`)**: Python desktop AQI data visualization dashboard (*Coursework / College Data Visualization Project*).
- **Evocentric (`github.com/aryan-dani/Evocentric`)**: Smart EV charging & parking platform — confirm Mahi's exact role before mentioning (`[[TODO]]`).
- **TTB Agro (`github.com/mahik504/ttb-agro`)**: B2B Agricultural Procurement platform — client/project work; confirm if Mahi wants this public or kept out of portfolio (`[[TODO]]`).
