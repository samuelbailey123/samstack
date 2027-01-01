---
name: frontend-design
description: Web UI references for motion, materials, typography, interaction states and accessibility.
---

# Web interfaces

The project's design system defines tokens, typefaces and shared components. A component's focus, hover, active, loading, empty and error states can each have different contrast and sizing needs.

- [Motion](references/motion.md) covers springs and gestures. Reversing a gesture from the current position and velocity avoids a jump.
- [Materials](references/materials.md) covers translucent bars, scrims and blur. Contrast depends on the content behind the overlay.
- [Typography](references/typography.md) covers scale, tracking and leading.

A narrow desktop window retains mouse input. Device emulation can expose touch layouts. Relevant accessibility states include light and dark surfaces, visible focus, WCAG AA contrast, `prefers-reduced-motion`, `prefers-reduced-transparency` and `prefers-contrast: more`.

Adapted from the `frontend-design` skill in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (Apache License 2.0, see `LICENSE.txt`), rewritten around simplicity, obvious interaction, accessibility and verification. The references come from [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md) @ `85e8e2363b71` (MIT, see `references/LICENSE`), distilled from Apple's WWDC talks.
