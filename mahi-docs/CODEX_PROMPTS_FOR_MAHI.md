# CODEX_PROMPTS_FOR_MAHI.md — Using Codex CLI / ChatGPT Plus Alongside Antigravity

You have **Codex CLI** (`AppData\Local\Programs\OpenAI\Codex\bin\codex.exe`) installed alongside Antigravity!

> **One-Time Fix Observed During Setup:** Our smoke test hit `401 token_expired` + `"The 'gpt-5.6-luna' model requires a newer version of Codex"`. Before running your first Codex task, run these two commands once in terminal:
> ```powershell
> codex update
> codex login
> ```
> *(Also on Windows PowerShell, pipe prompts with `"..." | codex exec -` or pass `< NUL` in `cmd` so Codex doesn't wait on stdin.)*

**Golden Rule:** Never have Antigravity and Codex edit the **same files** simultaneously. Let **Antigravity (Hydrogen)** lead layout, visual design, golden stills, CSS, and artwork integration; let **Codex** lead independent audits, GSAP state-machine JS, unit tests, asset verification scripts, and Playwright/Axe regression QA!

---

## Prompt 1 — Run After Filling `INTAKE.md` (Phase 0 Verification)
Paste into terminal (`cd C:\Users\Asus\Projects\mahi-portfolio`) or ask Antigravity to run it:
```bash
codex exec -s read-only "Read AGENTS.md, mahi-docs/INTAKE.md, agent-docs/REFERENCE_RECON.md, and agent-docs/CONTENT_AUDIT.md. Cross-check every measurement against reference/elaine/ and verify every project fact against mahik504's README/Model_Card docs. Output any factual gaps, missing asset dimensions, or hidden reference CSS quirks. Do not modify files."
```

## Prompt 2 — Build & Unit-Test the Single GSAP State Machine (Phase 3)
*(Run after Phase 2 static skeleton is approved!)*
```bash
codex exec -s workspace-write "Implement src/js/scene-sequence.js, src/js/clock.js (Asia/Kolkata IST Intl formatter), and Vitest unit tests in tests/ covering IDLE->SCANNING->STAMPING->SHUTTLE_ARRIVAL->EXPLORER_REVEAL->ORBIT_MOVEMENT->EXPLORE->RESET, pointer coordinate clamping, keyboard Enter/Space parity, and prefers-reduced-motion end-state. Follow AGENTS.md and agent-docs/MOTION_SPEC.md strictly. Run npm run test:unit and report exact output."
```

## Prompt 3 — Asset Contact Sheet & Optimizer (Phase 4)
*(Run after dropping artwork into `portfolio-inputs/illustrations/`!)*
```bash
codex exec -s workspace-write "Inspect all files in portfolio-inputs/illustrations/ and portfolio-inputs/project-media/ against agent-docs/ASSET_MANIFEST.md using sharp. Verify exact 4000x3000 layer alignment, check alpha channels on cutout layers, assemble any 5-frame walk sequence into an 800x600 transparent WebP, and generate a PNG contact sheet in portfolio-inputs/contact-sheet.png without modifying raw sources."
```

## Prompt 4 — Full Multi-Viewport Playwright + Axe QA Suite (Phase 7)
```bash
codex exec -s workspace-write "Write and run Playwright + @axe-core/playwright specs across 1440x900, 1280x800, 1024x768, 768x1024, 390x844, and 360x800 on every route in vite.config.js. Assert zero console/network errors, zero horizontal overflow, ticket click/keyboard launch & reset, mobile sidebar drawer open/escape, reduced motion static state, and npm run audit:colors exit 0. Write agent-docs/QA_REPORT.md with observed evidence."
```

## Prompt 5 — Goldfish Clean-Context Code Review Before Ship
```bash
codex review --base main
```
