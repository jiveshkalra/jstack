---
name: make-interfaces-feel-better
description: 'Use when UI feels off, flat, cramped or jumpy, or on a polish pass over built UI: concrete details for radius, alignment, shadows, wrapping, numbers, motion and hit areas.'
---

If a `local.md` sits next to this file, read it and follow it: it holds this setup's own additions.

Trial import (2026-12-16) from ECC (github.com/affaan-m/ecc, MIT), originally community PR #1659
by linus707. Keep it only if polish passes that use it come out visibly better.

The product's UI kit wins over anything here. Apply these details inside the kit's tokens; never
invent new radii, shadows or durations outside it.

## Core principles

### Concentric radius

For nearby nested rounded surfaces: `outer radius = inner radius + padding`. If padding is large,
treat the layers as separate surfaces instead of forcing the math. The aim is optical coherence.

### Optical alignment

Geometric centring is not always visual centring. Icon buttons, play triangles, arrows, stars and
asymmetric icons often need a small offset. Fix the SVG when possible; otherwise adjust padding by
a pixel.

### Shadows and borders

Borders for separation and focus rings. Layered, transparent, subtle shadows when a card, button,
dropdown or popover needs depth, so they work on any background.

### Text wrapping and numbers

- `text-wrap: balance` on headings and short titles.
- `text-wrap: pretty` on short-to-medium body text, captions, descriptions and list items.
- Neither on long prose, code or preformatted content.
- `font-variant-numeric: tabular-nums` on counters, timers, prices, tables and any updating number.

### Font smoothing

On macOS, apply antialiased smoothing at the root layout if the project does not already:

```css
html {
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
```

### Image outlines

Images get a subtle neutral inset outline so their edges do not blur into the surface. Never tint
it with the brand palette.

```css
img { outline: 1px solid rgba(0, 0, 0, 0.1); outline-offset: -1px; }
@media (prefers-color-scheme: dark) { img { outline-color: rgba(255, 255, 255, 0.1); } }
```

### Motion

- CSS transitions for interactive state changes (they retarget when the user changes intent);
  keyframes only for staged one-shot entrances or loading sequences.
- Enter: opacity plus a small `translateY`, optionally blur. Exit: shorter and quieter, about 150ms.
- Press: `scale(0.96)` for tactile buttons, removable when it distracts.
- Icon swaps: cross-fade with opacity, scale and blur, not an instant toggle.
- Never `transition: all`; name the properties. `will-change` only for first-frame stutter on
  `transform`, `opacity` or `filter`; never `will-change: all`.

### Hit areas

Interactive controls get at least a 40×40px hit area, ideally 44×44px. Expand small icons with a
pseudo-element, without overlapping neighbours.

## Review output

Report concrete changes as before/after rows, with file paths where not obvious. Omit principles
checked but not changed.

| Principle | Before | After |
| --- | --- | --- |
| Concentric radius | Same radius on parent and child | Parent radius accounts for padding |
| Tabular numbers | Counter shifts as digits change | Counter uses `tabular-nums` |

## Checklist

- Nested rounded elements are optically coherent.
- Icons are visually centred.
- Borders and shadows are each used for the right reason.
- Headings and short text avoid awkward wrapping.
- Dynamic numbers use tabular numerals.
- Images have neutral outlines where needed.
- Enter and exit motion is split, subtle and interruptible.
- Buttons have tactile active states without exaggerated motion.
- No `transition: all` or `will-change: all`.
- Small controls still have usable hit areas.
