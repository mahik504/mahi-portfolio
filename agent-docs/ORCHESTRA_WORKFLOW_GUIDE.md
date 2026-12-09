# ORCHESTRA_WORKFLOW_GUIDE.md — Orchestra 5.5.0 Capability Routing

`AGENTS.md` is the contract. Orchestra 5.5.0 keeps the task disciplined by loading ONLY the exact skill set needed per phase (`C:\Users\Asus\.gemini\config\skills\`).

## Orchestra Role Split
- **ORCHESTRA** = Control plane (`docs/ROUTING.md`, `AGENTS.md`, `docs/TASKS.md`)
- **SKILLS** = Scoped capabilities loaded per phase
- **AGENTS** = Antigravity (Gemini Hydrogen Extra High) + Codex CLI (`codex exec`)
- **REGISTRY** = Local `ASSET_MANIFEST.md` & `DEPENDENCIES.md`

## Phase-by-Phase Skill Loading Map

| Phase | Skills to Load | Explicit Skips |
|---|---|---|
| **0. Reference Recon** | `ow-reference-forensics`, `ow-site-recon` | Copying reference files, code, assets, or logos; `rea` |
| **1. Design Contract & Golden Stills** | `taste-design`, `ow-golden-still`, `ow-design-intelligence` | Building `src/` before desktop+mobile still PASS; 3D scenes |
| **2. Static MPA Scaffold** | `build-awwwards-quality-sites`, `ow-ui-assembly` (for clean modular vanilla patterns) | React/Tailwind kits; Lenis; competing UI libraries |
| **3. GSAP Mission Choreography** | `ow-motion-engineering`, `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance` | `gsap-react` (vanilla JS build); independent `setTimeout` chains |
| **4. Original Asset Integration** | *(Use `scripts/inspect_assets.mjs`, `scripts/tint_lineart.py`, Sharp contact sheet)* | `ow-3d-engineering`; stock photo fillers |
| **5. Case Studies** | `humanizer`, `verification-before-completion` | Unverified README badge metrics; invented client claims |
| **6. About, Play & Details** | `emil-design-eng`, `animate` | Over-animated noise; hover-only controls |
| **7. Visual, Responsive & A11y QA** | `impeccable`, `unslop`, `ow-qa`, `web-design-guidelines`, `ow-review-panel` | Reporting skipped checks as PASS |
| **8. Production & Ship** | `ow-ship-safe`, `ow-deploy` | Committing `reference/` or raw private files |

## Installed Skills Confirmed in `~/.gemini/config/skills/`
All required Orchestra skills above (`ow-reference-forensics`, `ow-site-recon`, `taste-design`, `ow-golden-still`, `build-awwwards-quality-sites`, `ow-motion-engineering`, `gsap-core`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance`, `impeccable`, `unslop`, `ow-qa`, `ow-review-panel`, `humanizer`, `emil-design-eng`, `ow-ship-safe`) are ALREADY installed locally!
- **CLI note:** System PATH currently has `orchestra` binary `3.1.0` (`C:\Users\Asus\go\bin\orchestra.exe`), while the `mahik504/orchestra-workflow` repository & installed Antigravity skills are `v5.5.0`. Follow the installed `v5.5.0` skill specs and `AGENTS.md` as authoritative.
