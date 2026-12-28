# Accessibility & Motion Safety Reference

WCAG 2.2 AA contrast, keyboard navigation, focus lifecycle, semantic HTML/ARIA, motion safety, and reflow requirements.

## Contrast (WCAG 2.2 AA)

- **Normal text**: >= **4.5:1** contrast against effective rendered background.
- **Large text** (>= 18pt / 24px regular, >= 14pt / 18.67px bold): >= **3:1**.
- **UI components & indicators**: >= **3:1** on input borders, checkboxes, toggles, active tabs, icons, and focus rings.
- Verify contrast in light and dark themes plus over translucent blur surfaces and imagery.
- Never signal status by color alone—pair color with icon, text label, or pattern.

## Keyboard & Focus Management

- Preserve logical `Tab` / `Shift+Tab` order matching visual flow; forbid positive `tabindex`.
- Bind `Escape` to dismiss the top-most open overlay (menu, popover, dialog, drawer).
- Implement `Arrow` key navigation for composite widgets (`listbox`, `menu`, `tablist`, `radiogroup`, `grid`, `toolbar`) with roving `tabindex` or `aria-activedescendant`, plus `Home` / `End` bounds.
- Trap focus inside open modal dialogs (mark background `inert` or `aria-hidden="true"`).
- **Restore focus** to the triggering control when any overlay closes (or nearest logical sibling if deleted).
- Display unmistakable `:focus-visible` rings (>= 2px width + offset), kept clear of sticky bars via `scroll-margin`.
- Include a "Skip to main content" link on multi-section shells with repeated navigation.

## Semantics & ARIA

- Use native elements first: `<button type="button">`, `<a href="...">`, `<input>` + `<label htmlFor="...">`, `<select>`, `<dialog>`, and landmark regions (`<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`).
- Never use clickable `<div>` or `<span>` elements as interactive controls.
- Supply `aria-label` or visually-hidden text for every icon-only button; mark decorative icons `aria-hidden="true"`.
- Announce async updates with live regions: `aria-live="polite"` (`role="status"`) for saves/toasts/counts; `aria-live="assertive"` (`role="alert"`) for urgent errors only.
- Keep `aria-expanded`, `aria-controls`, `aria-selected`, `aria-checked`, `aria-invalid`, `aria-describedby`, and `aria-busy` synchronized with component state.
- Link every validation error to its field via `aria-describedby` and set `aria-invalid="true"`.

## Motion Safety

- Provide mandatory `@media (prefers-reduced-motion: reduce)` handling for every non-essential animation:
  - Disable slides, zooms, parallax, bounces, and spring overshoots.
  - Replace spatial transitions with instant swaps or gentle opacity fades (<= 150ms).
  - Preserve legible non-motion state cues (focus rings, borders, static progress text).
- Never auto-play looping decorative motion > 5s without pause/stop control.
- Strictly forbid flashing > 3 times per second.
- Animate compositor-safe properties (`transform`, `opacity`, `clip-path`) only.

## Zoom, Reflow & Pointer Targets

- Pass **200% browser zoom** and **320px CSS viewport** reflow with zero horizontal clipping on non-tabular content.
- Never disable pinch-to-zoom (`user-scalable=no` or `maximum-scale=1` forbidden).
- Maintain **>= 44x44pt** interactive targets (exceeding WCAG 2.2 SC 2.5.8's 24px minimum).
- Provide single-pointer / keyboard alternatives for every drag-and-drop operation.
