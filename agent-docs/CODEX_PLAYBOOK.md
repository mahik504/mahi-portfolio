# CODEX_PLAYBOOK.md — Dual-Agent Codex CLI Playbook

Codex CLI (`codex-cli 0.142.2`, authenticated via ChatGPT Plus) runs directly inside `C:\Users\Asus\Projects\mahi-portfolio` alongside Antigravity (Gemini Hydrogen Extra High).

## Complementary Task Division
- **Antigravity (Hydrogen)** leads visual forensics, design system (`DESIGN.md`), golden stills, layout HTML/CSS, illustration integration, and interactive visual QA via Antigravity Browser.
- **Codex CLI** leads code architecture audits, centralized GSAP state-machine engineering, Node/Python asset automation, Vitest unit tests, Playwright + `@axe-core/playwright` regression suites, and production bundle audits.

## How Antigravity Invokes Codex CLI Non-Interactively
Always work on clean Git branches/worktrees or separate files so neither agent overwrites uncommitted edits!

```powershell
# Example 1: Phase 0 Independent Audit Check (Read-Only Sandbox)
codex exec -C C:\Users\Asus\Projects\mahi-portfolio -s read-only "Read AGENTS.md and agent-docs/REFERENCE_RECON.md + agent-docs/CONTENT_AUDIT.md. Cross-check every measurement against reference/elaine/ and flag any discrepancy, missing breakpoint detail, or unverified claim. Do not write app code."

# Example 2: Phase 3 GSAP State Machine & Unit Tests (Workspace Write on dedicated branch)
codex exec -C C:\Users\Asus\Projects\mahi-portfolio -s workspace-write "Implement src/js/scene-sequence.js and tests/ticket-state.test.js strictly following agent-docs/MOTION_SPEC.md and AGENTS.md. Ensure single GSAP timeline, Asia/Kolkata IST Intl formatter, keyboard Enter/Space parity, clamped stamp bounds, and prefers-reduced-motion end-state. Run npm run test:unit and report exact output."

# Example 3: Phase 7 Playwright Multi-Viewport + Axe A11y QA Suite
codex exec -C C:\Users\Asus\Projects\mahi-portfolio -s workspace-write "Write and run Playwright + @axe-core/playwright tests across 1440x900, 1280x800, 1024x768, 768x1024, 390x844, and 360x800 verifying zero horizontal overflow, ticket launch/reset, mobile drawer, reduced motion, zero console/network errors, and npm run audit:colors. Save screenshots to test-results/ and write agent-docs/QA_REPORT.md."

# Example 4: Phase 7 Diff Code Review (Goldfish / Clean Context)
codex review --base main
```

## Mandatory Handoff Protocol Between Antigravity & Codex
Every handoff message/commit must record:
1. Git branch + commit hash (or list of modified files)
2. Commands actually executed + exact exit codes/counts
3. Screenshot paths verified
4. Any check not run explicitly labeled `NOT_RUN`
