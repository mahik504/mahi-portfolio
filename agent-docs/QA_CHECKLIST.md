# QA_CHECKLIST.md — Launch Acceptance Gates

Every check below must be verified on the running app (`npm run build` + Playwright + Axe + real check output). Any unexecuted check must be reported as `NOT_RUN`.

## 1. Build, Cleanliness & Audit
- [ ] `npm ci` succeeds on clean tree
- [ ] `npm run build` exits `0` and emits all MPA routes in `dist/`
- [ ] `npm run audit:colors` exits `0` (zero `#1a52d4` / `elaine` / unapproved literals)
- [ ] `npm run test:unit` passes (ticket state transitions, `Asia/Kolkata` IST clock formatter, data integrity)
- [ ] Zero `reference/` files or `portfolio-inputs/` raw `.kra` sources inside `dist/`

## 2. Multi-Viewport Visual & Responsive Checks (Playwright)
Run screenshots and assertions at:
- [ ] `1440×900` (Primary Desktop — hero fits above the fold, `200px` left rail, `2-col` Selected Work)
- [ ] `1280×800` (Standard Laptop — zero panel clipping or text collision)
- [ ] `1024×768` (Small Desktop / Landscape Tablet)
- [ ] `768×1024` (Portrait Tablet — sidebar drawer active)
- [ ] `390×844` (Mobile — stacked panels, `4:3` platform, `4:1.8` bay, no desktop gate, zero horizontal overflow)
- [ ] `360×800` (Compact Android — readable ticket fields, touch buttons `>=44px`)

## 3. Interaction & Motion Gates
- [ ] Mission pass scan sweeps once (`850ms`) on hover/focus
- [ ] Stamp lands at pointer click coordinate clamped inside ticket bounds (or centered on keyboard Enter/Space)
- [ ] Single GSAP timeline cleanly sequences stamp -> splatter -> shuttle slide -> seated explorer -> orbit scroll -> captions -> reset
- [ ] Clicking `↺ reset` returns exact `IDLE` state with zero duplicate listeners
- [ ] Top nav progress fill tracks visible section (`home`/`work`) & persists smoothly across `about`/`play`/case-study pages
- [ ] Recruiter Mode opens, persists `?recruiter=true`, displays live `IST` clock, and exits cleanly
- [ ] Play Doodle Pad draws smoothly (`perfect-freehand`), increments stroke count, undoes, clears
- [ ] All speech bubbles (avatar, platform explorer, footer companion, peeking doodle) dismiss via outside click & Escape

## 4. Accessibility & Performance
- [ ] `@axe-core/playwright` zero critical/serious violations across Home, About, Play, and Case Studies
- [ ] Full keyboard Tab order + visible `:focus-visible` outlines on every page
- [ ] `prefers-reduced-motion: reduce` test renders complete static final scene immediately
- [ ] Zero console errors and zero HTTP `>= 400` image/font/script requests
- [ ] All images decoded with valid `naturalWidth > 0`, lazy-loading below the fold
- [ ] Lighthouse Performance / Accessibility / Best Practices / SEO captured after final build
