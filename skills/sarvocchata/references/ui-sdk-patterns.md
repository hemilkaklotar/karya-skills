# UI SDK Patterns Reference

Token-first architecture, composable SDK primitives, complete 8-state matrix, responsive ergonomics, and data-dense UI rules.

## Token-First Architecture

- Enforce three strict token tiers:
  1. **Primitive**: raw palette, spacing, radius, and type scales (`color-neutral-900`, `space-4`).
  2. **Semantic**: intent-based roles (`surface-canvas`, `surface-elevated`, `text-primary`, `border-subtle`, `accent-primary`, `status-danger`).
  3. **Component**: scoped bindings mapping to semantic tokens (`button-bg-primary`, `input-border-error`).
- Reference semantic/component tokens only inside UI components; forbid raw hex/RGB/HSL overrides when tokens exist.
- Guarantee **dark/light mode parity** by swapping semantic roots—never scatter ad-hoc dark-mode patches inside leaf components.
- Preserve dynamic brand/tenant theming: inherit CSS custom properties/theme context cleanly with zero hardcoded brand colors.
- Deprecate tokens explicitly; never silently invert a semantic token's contrast role.

## Composable SDK Primitives

- Separate **headless behavior** (keyboard handling, focus trap, ARIA wiring, state machine) from visual skins.
- Support both **controlled** (`value`/`onChange`) and **uncontrolled** (`defaultValue`) modes on stateful inputs and disclosures.
- Forward `ref` to the real interactive DOM element for focus, anchoring, and measurement.
- Enforce strict typed contracts (discriminated unions for mutually exclusive variants, extend native element props, zero `any`).
- Compose compound APIs (`Dialog.Trigger`, `Dialog.Content`, `Dialog.Title`) instead of boolean prop explosions.
- Render overlays via portals on a finite z-index scale (`base`, `sticky`, `dropdown`, `overlay`, `modal`, `toast`, `tooltip`)—forbid arbitrary `z-[9999]`.

## Complete 8-State Matrix

| State | Requirement | Verification Check |
| --- | --- | --- |
| `default` | Calm resting affordance using semantic tokens | Clear actionability without hover |
| `hover` | Subtle tonal/elevation cue guarded by `@media (hover: hover)` | No sticky hover on touch |
| `focus-visible` | High-contrast ring (>= 2px, offset) on keyboard focus | Never removed with bare `outline: none` |
| `active` | Immediate tactile response (< 100ms, scale/tint) | Visually distinct from hover/default |
| `disabled` | Reduced contrast/opacity, `disabled`/`aria-disabled`, inert pointer | Screen-reader + visual parity |
| `loading` | Geometry-matched skeleton or fixed-width inline spinner | Zero CLS; duplicate submit blocked |
| `empty` | Clear explanation + one primary actionable next step | Never renders an empty void |
| `error` | Specific inline recovery text linked via `aria-describedby` + retry | Preserves user input; no silent failure |

- Include **`optimistic`** state handling for mutations exceeding 150ms latency with clean rollback + inline retry banner on failure.

## Responsive & Touch Ergonomics

- Build **mobile-first** with fluid CSS Grid/Flexbox and `min-width` breakpoints.
- Place **sticky bottom action bars** (padded with `env(safe-area-inset-bottom)`) on compact mobile flows for thumb reachability.
- Enforce **>= 44x44pt minimum touch targets**; expand hit areas on compact icons via padding or pseudo-elements.
- Set `min-w-0` on shrinking flex/grid children containing text, code, or tables to eliminate horizontal blowout.
- Truncate secondary copy intentionally with accessible reveal/wrap for critical identifiers, amounts, emails, or error strings.

## Data-Dense UI Rules

- Right-align numeric columns with `tabular-nums` for crisp vertical scanning.
- Use sticky table headers and clear horizontal overflow scroll cues on narrow screens.
- Disclose secondary row metadata progressively (drawer, expansion, or action menu) instead of cramming excessive columns.
- Scope refetch skeletons to individual panels/rows instead of blanking the whole shell.
