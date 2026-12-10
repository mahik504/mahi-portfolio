# PROJECT_FACTS.md — Verified Content Source of Truth for Case Studies

Use this file when drafting copy in Phase 5. Every claim must cite a verified source file or Mahi's confirmed `mahi-docs/INTAKE.md`.

## 1. AstroVerse / AstroLens (`https://github.com/mahik504/AstroVerse`)
- **Status:** Open-Source Research Stack & Web Inspection Client (`MIT`)
- **Authors:** Mahaveer Singh Gehlot, Shruti Srivastava, Taher Babat (Dept. of Computer Engineering & Technology, MIT-WPU, Pune) — *owner split `[[TODO]]`*
- **Core Stack:** PyTorch (`EvoMoE`), FastAPI (`services/evonex-api`), Next.js (`apps/astrolens-web`), Savitzky-Golay + BLS photometric pipeline
- **Verified Specs (`docs/ARCHITECTURE.md`, `docs/Model_Card.md`):**
  - `1,485,605` trainable parameters across 3 experts:
    1. Multi-Scale 1D CNN (`kernels 5, 11, 21`, `1,040,321` params) — local transit dip shape (`U` vs `V`).
    2. Folded-Sequence Transformer (`100` patches × `20`, `2` encoder layers, `4` heads, `427,617` params) — periodic structure.
    3. Physics MLP (`12` TESS Input Catalog stellar columns, never sees flux) — physical plausibility.
  - Softmax gate emits interpretable per-expert weights `(g_cnn, g_trans, g_phys)` with every binary prediction.
  - Manuscript CPU benchmark: `7.64 ms` median per target (batch size `1`, PyTorch `2.12.1`, `100` calls after `20` warm-up calls).
- **Honest Limitation:** `Model_Card.md` explicitly records AUPRC, F1, and ECE on catalog-scale held-out TOI sets as **"Pending Large-Scale Run"**.
- **Staged Verified Media (`portfolio-inputs/project-media/astroverse/`):** `astrolens-cockpit.png`, `astrolens-specs.png`, `architecture.svg`, `fig_pipeline.png`, `fig_evomoe_pub.png`, `fig_lightcurves.png`, `fig_cases.png`.

## 2. XplainAI (`https://github.com/mahik504/XplainAI`)
- **Status:** Epistemic Research OS Prototype (`v3.5.0`, `MIT`, associated with IIIT Pune hackathon finals — *exact event/role/team `[[TODO]]`*)
- **Core Stack:** TypeScript monorepo (`neural-navigator`, `pnpm`), ReactFlow (2D DAG), Three.js/WebGL (3D constellation), Python/LangGraph multi-agent backend, Redis Lua rate-limiting circuit breakers, MCP server
- **Verified Mechanism (`README.md`):**
  - Decomposes synthesized answers into atomic claims.
  - Grounds each claim against retrieved raw document chunks using semantic similarity + BM25 lexical overlap + domain weights + contradiction penalty (`EGI 2.0`).
  - Exposes 4 inspectable canvas modes: Overview, Evidence (bounding-box passages), 2D/3D Knowledge Graph, and Sources Dossier.
- **Honest Limitation:** Focus case study on claim-grounding architecture and contradiction auditing; do not broadcast badge percentages without verified dataset context.
- **Staged Verified Media (`portfolio-inputs/project-media/xplainai/`):** `01_hero_workspace_canvas.png`, `02_live_research_cockpit.png`, `03_3d_evidence_constellation.png`, `04_settings_and_models.png`, `02-2d-flow-dag.png`, `04-sources-dossier.png`.

## 3. Orchestra Workflow (`https://github.com/mahik504/orchestra-workflow`)
- **Status:** Open-Source Agent Control Plane (`v6.0.0` in `VERSION` & live `README.md`; historical tags back to `v4.6.0` anchored in git)
- **Owner:** Mahaveer Singh Gehlot (`mahik504`) — *confirm solo authorship in `INTAKE.md`*
- **Core Stack:** Go runtime (`runtime/`), deterministic task router (`orchestra compile`), `docs/ROUTING.md`, registries (`290 resources, 114 skills, 42 routes` reported in README), multi-host adapters (Antigravity, Cursor, Claude Code, Codex, jcode, agents host), private Obsidian/Karpathy memory separation
- **Verified Design (`README.md`, `ARCHITECTURE.md`):**
  - Core separation: `ORCHESTRA = CONTROL PLANE | SKILLS/MCPs/PLUGINS/LIBS = CAPABILITIES | AGENTS = EXECUTORS | BRAIN = PRIVATE VAULT | REGISTRY = RESOURCE KNOWLEDGE`.
  - Strict epistemic discipline: skipped checks print `NOT_RUN` / `ABSENT` / `NOT_APPLICABLE`, never `PASS`.
- **Honest Limitation:** Check live `VERSION`, `ARCHITECTURE.md`, and real command outputs before publishing internal telemetry; never fabricate paired-eval wins without measured data.
- **Media Required:** Clean high-contrast `#810036`/`#F6E9EE` simplified thumbnail cover + full inspectable diagram inside case study + redacted real `orchestra` CLI capture.

## 4. Limitless Claude (`https://github.com/mahik504/limitless-claude`)
- **Status:** Active CLI & Routing Runtime (`v8.5.0`, `MIT`)
- **Owner:** Mahaveer Singh Gehlot (`mahik504`) — *confirm solo authorship in `INTAKE.md`*
- **Core Stack:** Node.js (`>=22`), OmniRoute local gateway (`127.0.0.1:20128`), priority routing combos, Claude Code / Claude Desktop 3p config integration, `doctor` diagnostics
- **Verified Mechanism (`README.md`, `package.json`):**
  - Decouples client agent UX from single-provider rate limits using strict priority routing combos and automatic HTTP 429/outage cascading.
  - Enforces secret-hygiene boundaries and local diagnostic checks (`scripts/doctor.js`).
- **Honest Limitation:** Model availability and response latency depend on upstream provider endpoints; verify current local `doctor` output before citing test counts.
- **Media Required:** Architecture routing diagram (Client -> Limitless -> OmniRoute -> Priority Tier Cascade) + redacted real CLI `limitless doctor` capture.

## 5. Creative Lab Projects (`/play.html`)
- **Code&Paint (`v5.0.0`)** & **Code&Colors (`v1.0.0`, `https://code-colors.vercel.app`)**: Generative algorithmic painting engines translating images, video, 3D meshes (`Three.js r160`), and FFT audio into live-streaming JavaScript brushstrokes across 48 tactile styles. *(Real `.webp` artwork already staged!)*
- **LYRA (`Prototype 1`)**: Local-first voice/text operator over R3F crimson orb & Obsidian Brain (`DEMO · NOT ONLINE` honesty chip until live key configured).
- **AirLens**: College Python AQI visualization dashboard.
