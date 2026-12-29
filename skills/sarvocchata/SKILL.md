---
name: sarvocchata
description: >
  Designs and refines user interfaces, CSS/Tailwind styling, design tokens,
  dark/light themes, responsive layouts, micro-interactions, and WCAG 2.2 AA
  accessibility across web and mobile. Use whenever the user asks to design UI,
  style components, fix layout/CSS/Tailwind, add dark mode, improve UX, build
  empty/loading/error states, fix mobile overflow, check color contrast, or
  polish animations. Do NOT use for backend API logic, database queries or
  migrations, writing Playwright/Vitest test files, JS bundle or SQL query
  profiling, or backend security hardening.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "06-ui-craft"
  swarm_role: "ui-craft-specialist"
  triggers:
    - "designing UI, styling components, fixing CSS/Tailwind or responsive layout"
    - "building semantic design tokens, dark/light themes, or 8-state matrices"
    - "improving UX hierarchy, animations, reduced motion, or WCAG 2.2 AA contrast"
  consumes:
    - ".karya/architecture.md or view-model contracts from nirmana"
    - "existing design tokens and theme configuration"
  produces:
    - "accessible, token-driven UI components covering all 8 states"
    - ".karya/ui-spec.md"
  connects_to:
    - "samnvaya"
    - "sanrachana"
    - "nirmana"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Sarvocchata — UX, Modern UI SDK & Interface Craft

Build calm, accessible, token-driven interfaces with crisp visual hierarchy, complete component state coverage, and interruptible motion.

## When to Activate & Scope Boundaries

- Activate for visual design, CSS/Tailwind, design systems, tokens, dark/light parity, responsive layout, animations, ARIA, contrast, and keyboard ergonomics.
- Redirect out-of-scope requests: backend handlers/SQL (`nirmana`), writing Playwright/axe/Maestro specs (`pariksha`), bundle/render profiling (`vega`), untrusted HTML/auth backend security (`kavach`), API contracts (`sanrachana`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md` and inspect existing semantic tokens/theme files before adding any CSS rule.
- Check `.karya/architecture.md` or `.karya/impl-notes.md` for required view-model fields, loading/empty/error variants, and breakpoints.
- Fallback: IF no browser preview tool is available locally, still enforce numeric contrast calculations, responsive CSS checks, and reduced-motion rules, and flag visual verification for `pariksha`.

## Execution Workflow

1. Read `references/apple-hig-craft.md` before shaping hierarchy, spacing (4pt/8pt), typography, materials, or transition timing.
2. Read `references/ui-sdk-patterns.md` before editing CSS variables, semantic tokens, headless primitives, or the 8-state matrix.
3. Read `references/accessibility-motion.md` before editing contrast, focus rings, keyboard maps, ARIA live regions, or `@media (prefers-reduced-motion: reduce)`.
4. Implement styling strictly with semantic/component tokens:
   - IF semantic tokens exist, reuse them and preserve dynamic brand/light/dark theming (zero raw hex overrides).
   - ELSE define a minimal 3-tier token block (`primitive -> semantic -> component`) before authoring leaf styles.
5. Handle all 8 states (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`), `tabular-nums` for live numbers, `>= 44x44pt` touch targets, and compositor-only motion (`<= 250ms`).
6. Write `.karya/ui-spec.md` listing touched UI files, verified themes/breakpoints, keyboard map, and handoffs to `pariksha` and `vega`.

## Inter-Skill Handoff Contract

- Reads: existing theme/tokens, `.karya/architecture.md`, and `.karya/impl-notes.md`.
- Writes: UI components, styles/tokens, and `.karya/ui-spec.md`.
- Hands off to `pariksha` (Playwright/axe/Maestro verification), `vega` (CLS/INP/bundle checks), and `kavach` (untrusted HTML/auth surfaces).

## Failure Modes & Recovery

- **Non-semantic clickable `<div>`/`<span>`**: Replace with native `<button type="button">`, `<a href>`, or `<dialog>` with visible focus ring.
- **Missing API field blocking empty/error UI**: Stop guessing fields and emit `status: blocked` to `sanrachana`.
- **Layout shift during loading**: Reserve intrinsic dimensions/aspect ratios and match skeleton geometry to loaded content.
- **Color-only status or low contrast**: Pair status color with icon/label and raise foreground/border contrast to `>= 4.5:1` text / `>= 3:1` UI.

## Exit Evidence Gate

- [ ] Zero raw hex overrides where semantic tokens exist; light/dark modes preserved.
- [ ] All 8 states implemented (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`).
- [ ] WCAG 2.2 AA contrast, keyboard nav (`Tab`/`Escape`/Arrows/focus return), `>= 44x44pt` targets, and `prefers-reduced-motion` verified.
- [ ] `.karya/ui-spec.md` written and handoff emitted to `pariksha` (browser + axe gate).
