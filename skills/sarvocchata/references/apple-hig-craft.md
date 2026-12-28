# Apple HIG Craft Reference

Visual hierarchy, spatial rhythm, typography, materials, motion physics, and direct manipulation rules.

## Clarity, Deference, Depth

- Limit each viewport section to **one primary CTA**; style secondary actions as outline, ghost, or overflow menu items.
- Separate figure from ground using tonal surfaces and whitespace before reaching for 1px borders.
- Strip redundant card-in-card nesting, decorative dividers, and competing accents to maximize signal-to-noise ratio.
- Keep navigation bars, toolbars, and side rails visually quiet so content holds center stage.
- Reserve elevation shadows for transient/layered surfaces (menus, popovers, sheets, modals, dragged cards).
- Use concise verb-first labels ("Publish release", "Revoke token") instead of vague copy ("OK", "Submit").

## Spatial Rhythm & Optical Alignment

- Snap spacing to a **4pt base unit** and **8pt layout grid** (`4, 8, 12, 16, 24, 32, 48, 64`).
- Keep internal component padding tighter than external section gaps (Gestalt proximity).
- Balance control padding with vertical <= horizontal ratios (`8px 16px`, `10px 18px`).
- Align icons optically against text cap-height/x-height (nudge asymmetric glyphs like play triangles or chevrons).
- Match icon stroke weight to adjacent font weight (1.5px stroke with 400–500 text; 2px with 600–700).
- Apply `env(safe-area-inset-*)` on mobile/tablet so content clears notches, dynamic islands, and home indicators.

## Typography

- Use a structured type scale (display, heading, body, label, caption); forbid arbitrary ad-hoc sizes.
- Constrain prose measure to **55–75ch** with `1.45–1.6` body line height and `1.1–1.25` heading line height.
- Enforce `font-variant-numeric: tabular-nums` on every fare, price, metric, counter, table column, badge, and timer.
- Establish hierarchy through weight and semantic ink contrast before enlarging font size.
- Use `text-wrap: balance` on display headings and `text-wrap: pretty` on long body paragraphs.
- Keep body text >= 14px (16px default on mobile inputs to prevent iOS auto-zoom); reserve 12px for metadata labels.
- Tighten tracking slightly on display headings (`-0.01em` to `-0.03em`) and open slightly on uppercase micro-labels (`+0.04em` to `+0.08em`).

## Materials & Motion

- Use subtle blur/translucency (`backdrop-filter`) sparingly on chrome layers with solid high-contrast fallbacks under `@supports not (backdrop-filter: blur(1px))` and `prefers-reduced-transparency: reduce`.
- Drive spatial movement with **spring physics** (critically damped, calm settling) instead of stiff linear eases.
- Ensure every animation is **interruptible and retargetable**—never lock user input behind an active transition.
- Cap micro-interactions at **150–250ms** (sheets/drawers up to 350ms).
- Animate compositor-only properties (`transform`, `opacity`, `clip-path`); never animate `width`, `height`, `top`, `left`, or `margin`.
- Guarantee **zero CLS**: reserve aspect ratios/dimensions, match skeleton geometry to loaded views, and preserve button widths during loading states.

## Feedback & Direct Manipulation

- Deliver visual or tactile press feedback within **100ms** of pointer or key activation.
- Use optimistic UI for low-risk fast mutations, paired with deterministic rollback and inline recovery notice on failure.
- Prefer **undo toasts** over blocking confirm dialogs for reversible actions (archive, dismiss, reorder).
- Reserve modal confirmation dialogs for irreversible high-impact actions (delete, billing charge, key revocation) naming the consequence on the primary destructive control.
