# Mahi — The Orbital Observatory Portfolio

> Personal developer portfolio for **Mahaveer Singh Gehlot (`mahik504`)** — AI Engineering, Explainable ML, Agent Infrastructure & Creative Computing.

## Current Workspace Status

This repository is initialized in **Pre-Phase 0 / Ready-for-Kickoff** state (complete SDE, SDKs, reverse-engineered reference docs, agent playbooks, and Mahi preparation guides are staged; production HTML/CSS/JS build intentionally awaits Phase 0 & Phase 1 approvals).

## Directory Structure

| Folder | Purpose | Who Uses It |
|---|---|---|
| [`AGENTS.md`](./AGENTS.md) | Authoritative project contract & dual-agent rules | Antigravity + Codex |
| [`agent-docs/`](./agent-docs/) | Full reverse-engineering audit, specs, token rules, phase prompts, Codex CLI playbook, QA checklist | Antigravity + Codex |
| [`mahi-docs/`](./mahi-docs/) | Plain-English roadmap, `INTAKE.md` checklist, Krita/Inkscape drawing & prompt guides, OBS capture guide, Codex prompts | Mahaveer (Mahi) |
| [`portfolio-inputs/`](./portfolio-inputs/) | Input dropbox (already pre-populated with verified media synced from Mahi's GitHub repos) | Mahi -> Agents |
| [`scripts/`](./scripts/) | Python single-ink line-art tinting (`tint_lineart.py`), Node/Sharp asset inspector, colour-leak auditor | Agents + Mahi |
| [`reference/`](./reference/) | Gitignored read-only reference archive (`ela1ne0/portfolio2026-7` + live screenshots) | Read-only study |

## Quick Commands

```bash
# Inspect all staged assets, pixel sizes, and alpha channels
npm run assets:inspect

# Run single-ink (#810036) transparent conversion on monochrome line art
py -3 scripts/tint_lineart.py --input raw-sketch.png --output out.png

# Audit source files for hardcoded colours or reference leaks (once src/ exists)
npm run audit:colors
```

## Next Step

1. Mahi opens [`mahi-docs/START_HERE.md`](./mahi-docs/START_HERE.md) and fills out [`mahi-docs/INTAKE.md`](./mahi-docs/INTAKE.md).
2. Run **Phase 0 & Phase 1** in Antigravity (using Gemini Hydrogen Extra High + Codex CLI review) to generate and approve the desktop & mobile golden stills before coding the site.
