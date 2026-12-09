# COLOUR_MAP.md — Reference Colour Translation & Zero-Leak Audit

| Reference Role (Cobalt System) | Orbital Observatory Token (`src/css/tokens.css`) | Hex / Value |
|---|---|---|
| `#1a52d4` primary cobalt | `var(--brand)` | `#810036` |
| `#153fb0` dark cobalt | `var(--brand-dark)` | `#560024` |
| `#4a7ae8` light cobalt | `var(--brand-bright)` | `#A6144F` |
| Soft cobalt illustration tint | `var(--brand-soft)` | `#DFB6C6` |
| Pale wash / tag hover | `var(--brand-wash)` | `#F6E9EE` |
| `#1a2744` dark navy ink | `var(--ink)` | `#221319` |
| `#f5f0e6` warm cream | `var(--paper)` / `var(--surface)` | `#FBF8F6` / `#FFFFFF` |
| `#c8001e` red stamp | `var(--stamp)` | `#0B6E63` |
| Live telemetry dot / brass mark | `var(--accent-brass)` | `#B58338` |
| `rgba(26, 82, 212, a)` | `rgba(129, 0, 54, a)` / `--brand-*` | — |
| `rgba(26, 39, 68, a)` | `rgba(34, 19, 25, a)` / `--ink-*` | — |
| `rgba(200, 0, 30, a)` | `rgba(11, 110, 99, a)` | — |

## Mandatory Audit Command (Run Before Every Gate)
```bash
npm run audit:colors
```
`scripts/audit_colors.mjs` automatically fails (exit code 1) if any production HTML, CSS, JS, or SVG contains `#1a52d4`, `#153fb0`, `#4a7ae8`, `#1a2744`, `#c8001e`, RGB equivalents, or the string `elaine`. Every remaining literal outside `src/css/tokens.css` (e.g., third-party icons or browser dot chrome) must be explicitly justified.
