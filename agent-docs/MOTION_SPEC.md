# MOTION_SPEC.md — Single-Owner GSAP Choreography & Accessibility Contract

## 1. Motion Ownership Rules
1. **Single Timeline Owner:** `src/js/scene-sequence.js` exports a centralized **GSAP Timeline** (`gsap.timeline({ paused: true })`) governing the entire launch sequence. Zero independent `setTimeout` cascades.
2. **No Competing Owners:** CSS handles static hover/focus transitions and continuous loops (`cityScroll` / `buildingsScroll` / `explorerBob` via `transform`) ONLY when GSAP does not animate those same CSS properties.
3. **Native Scroll + ScrollTrigger Only:** No Lenis or second scroll library. Use `IntersectionObserver` for top nav stop spy & footer reveal, and GSAP `ScrollTrigger` only where scroll-linked scrub (`about-shuttle-body.png`) adds genuine craft.

---

## 2. Launch State Machine

```text
IDLE
  ├─ (fine-pointer hover OR keyboard focus on #ticket-card) ──▶ SCANNING
  └─ (direct click / tap / Enter / Space) ──────────────────────▶ STAMPING
SCANNING
  ├─ (850ms scan completes) ──▶ READY
  └─ (activation during scan) ─▶ STAMPING
READY
  └─ (click / tap / Enter / Space inside ticket) ───────────────▶ STAMPING
STAMPING (t = 0.00s)
  ├─ Clamp pointer coordinate inside ticket bounds (or center on keyboard/tap without pointer coords)
  ├─ Place & stamp orbital seal (`--stamp: #0B6E63`, 0.32s overshoot + `#roughen` filter)
  ├─ Emit 18–22 lightweight pooled splatter specks (`--stamp`)
  ├─ Wipe out `click-to-launch` instruction + optionally slide hand out cleanly
  ├─ Optional WebAudio thud/beep (strictly off unless user unmuted or post-gesture subtle tactile click)
  └─ Play Platform Caption 1 typewriter (`0.35s`)
SHUTTLE_ARRIVAL (t = 0.40s -> 1.90s)
  └─ `research-shuttle-layer` glides from `translate(115%, -6%) rotate(3deg)` to `(0, 0) rotate(0)` behind gantry column (`1.5s`, `power3.out`)
EXPLORER_REVEAL (t = 2.15s -> 2.85s)
  └─ `explorer-seated` fades in inside observation bay (`0.7s`) + Caption 2 types in
ORBIT_MOVEMENT (t = 2.60s+)
  └─ `orbit-strip` CSS infinite horizontal loop un-pauses (`animation-play-state: running`)
EXPLORE (t = 3.40s+)
  ├─ Reveal non-intrusive `explore missions` cue + `↺ reset` button
  └─ Optional gentle scroll to `#work` ONLY if user hasn't already scrolled manually!
RESET
  └─ `tl.progress(0).pause()`, clear splatters, clear captions, pause orbit strip, restore `IDLE` without duplicating event listeners
```

---

## 3. Live Clock & Regional Spec
- Ticket Date & Time and Recruiter Mode Clock **must** use `Intl.DateTimeFormat` pinned to `timeZone: "Asia/Kolkata"` labeled `IST` (e.g., `09 DEC` / `05:10:35 PM IST`) so visitors globally see Mahi's real Pune observatory time.

---

## 4. Accessibility & Reduced Motion (`prefers-reduced-motion: reduce`)
- When `(prefers-reduced-motion: reduce)` matches:
  - Immediately present the composed scene end-state (`research-shuttle-layer` docked, `explorer-seated` visible, captions rendered in full instantly, zero parallax/looping CSS animations).
  - Typewriter sets `aria-label` to full text and renders without per-character screen-reader announcements.
  - Ticket stays keyboard-operable (`<button>` or `role="button"` + `tabindex="0"` + Enter/Space activation + visible `:focus-visible` ring).
  - Custom cursor (`src/js/cursor.js`) loads ONLY when `window.matchMedia('(hover: hover) and (pointer: fine)').matches` and `prefers-reduced-motion` is not `reduce`, and never removes focus indicators or blocks native interactive states on touch.
  - Off-screen/hidden-tab animations pause cleanly (`document.visibilityState` + `IntersectionObserver`).
