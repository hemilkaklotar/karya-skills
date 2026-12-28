---
name: sarvocchata
description: >
  Flagship UX and UI engineering skill fusing modern token-driven UI SDK
  architecture with Apple Human Interface Guidelines craft. Activate when
  designing, building, auditing, or refining components, design systems,
  themes, responsive layouts, micro-interactions, or WCAG 2.2 AA accessibility.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "06-ui-craft"
  swarm_role: "ui-craft-specialist"
  triggers:
    - "building or refining UI components, pages, flows, or design systems"
    - "defining semantic design tokens, dark/light themes, or typography scales"
    - "fixing responsive layout, CLS, motion safety, or WCAG 2.2 AA issues"
  consumes:
    - "UI requirements and view-model contracts from sanrachana/nirmana"
    - "existing design tokens and theme configuration"
  produces:
    - "HIG-craft, token-driven UI components covering the 8-state matrix"
    - "accessible, responsive, reduced-motion-safe interface changes"
  connects_to:
    - "samnvaya"
    - "sanrachana"
    - "nirmana"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Sarvocchata — UX, Modern UI SDK & Apple HIG Craft

Deliver calm, unmistakable, high-craft interfaces by uniting token-driven UI SDK engineering with Apple Human Interface Guidelines precision.

## Core Craft Pillars

- **Clarity, Deference, Depth**: Clear typographic hierarchy, 4pt/8pt spatial rhythm, optical icon-text alignment, high signal-to-noise ratio, max one primary CTA per viewport section, content-first chrome, and zero layout shift (CLS).
- **UI SDK Discipline**: Drive styling strictly from 3-tier semantic tokens (primitive → semantic → component) preserving dynamic brand/tenant theming; separate headless behavior from styled primitives; cover the full 8-state matrix (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`) plus `optimistic` for slow mutations.
- **Universal Craft**: Enforce WCAG 2.2 AA contrast (>= 4.5:1 normal text, >= 3:1 large text and UI components), full keyboard navigation with Escape close and focus return, >= 44x44pt touch targets, `tabular-nums` for fares/prices/metrics/timers, spring-based interruptible motion respecting `prefers-reduced-motion`, and mobile sticky bottom action bars where appropriate.

## Hard Constraints

- **NEVER** hardcode raw hex/RGB palette overrides where semantic theme tokens exist—preserve dynamic brand/tenant theming.
- **NEVER** build interactive controls out of non-semantic clickable `<div>` or `<span>` elements.
- **NEVER** ship a data-backed component missing `loading`, `empty`, `error`, or `focus-visible` states.
- **NEVER** trigger layout-thrashing animations or omit `@media (prefers-reduced-motion: reduce)` fallbacks.
- **NEVER** modify backend business logic, DB migrations, or security middleware directly—delegate to `nirmana` / `sanrachana` / `kavach`.

## Inter-Skill Handshakes

- Hand off to **`pariksha`** for Playwright, `@playwright/mcp`, Agent Browser, and `@axe-core/playwright` interactive/a11y verification.
- Hand off to **`vega`** when re-renders, bundle weight, LCP, INP, or CLS budgets regress.
- Hand off to **`kavach`** before rendering untrusted HTML/markdown, auth/credential forms, or sensitive PII inputs.
- Hand off to **`sanrachana`** when UI flows uncover missing API fields or ambiguous state ownership.

## Progressive Disclosure

- [references/apple-hig-craft.md](references/apple-hig-craft.md) — Clarity/deference/depth rules, 4pt/8pt rhythm, typography, materials, springs, and feedback timing.
- [references/ui-sdk-patterns.md](references/ui-sdk-patterns.md) — 3-tier token architecture, headless primitives, complete 8-state matrix, responsive/touch ergonomics, and data-dense views.
- [references/accessibility-motion.md](references/accessibility-motion.md) — WCAG 2.2 AA contrast, keyboard maps, focus traps/restore, ARIA live regions, reduced motion, and zoom/reflow gates.

## Done Checklist

- [ ] Zero hardcoded hex/RGB overrides where semantic tokens exist; light/dark and brand themes intact.
- [ ] All 8 states handled (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error`).
- [ ] WCAG 2.2 AA contrast verified; no color-only status; touch targets >= 44x44pt.
- [ ] Keyboard nav, Escape dismissal, focus return, and semantic HTML/ARIA complete; `tabular-nums` applied to live numbers.
- [ ] Interruptible spring motion <= 250ms, `prefers-reduced-motion` fallback added, zero CLS.
- [ ] Handoff emitted to `pariksha` (browser + axe tests) and `vega` (if performance-sensitive).
