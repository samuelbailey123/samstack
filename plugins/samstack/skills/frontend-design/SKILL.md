---
name: frontend-design
description: "Design and build web interfaces that are simple, obvious to use and checked rendered. Use when creating or restyling a page or component, showing design options, or building gestures, springs, blur or type."
---

# Frontend design

If the project already has tokens, fonts or a component library, read them first and extend them: a second aesthetic beside the first reads as a bug, and the project's design system wins over anything here. With nothing there, set a design language that fits what the product is for and how it should feel.

## Design

- Show a visual choice built with the real tokens, fonts and components, options side by side, because nobody can judge a design from a wireframe or a description.
- Each element earns its place, and the primary action is evident without instructions. Simple is not sparse: add the context that removes a guess.
- Finish each state: hover, focus, active, empty, loading and error.
- Start from `system-ui` and take another face for a reason you can name. Arial, Inter, purple-on-white gradients and stock layouts mark a design nobody chose.

## Motion, materials and type

Motion starts from the current on-screen value, inherits the user's velocity, and can be grabbed and reversed at any instant. Before building one of these, read its values and formulas:

- anything that moves or responds to touch: [references/motion.md](references/motion.md);
- translucent bars, sheets, scrims, blur: [references/materials.md](references/materials.md);
- type scale, tracking, leading: [references/typography.md](references/typography.md).

Settle a gesture in an interactive prototype, then replay it at 10% speed in the DevTools animation panel, where jumps show up.

## Verify before done

Code that reads right often renders wrong, so screenshot the key states and check:

- light and dark on each surface, including overlays and inverted buttons;
- a mobile viewport with device emulation, since a narrowed desktop window keeps the pointer and misses the touch layout;
- WCAG AA contrast against the actual background, and visible focus;
- `prefers-reduced-motion` (short cross-fades), `prefers-reduced-transparency` (solid surfaces) and `prefers-contrast: more` (near-solid with a border);
- no console errors.

Adapted from the `frontend-design` skill in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (Apache License 2.0, see `LICENSE.txt`), rewritten around simplicity, obvious interaction, accessibility and verification. The references come from [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md) @ `85e8e2363b71` (MIT, see `references/LICENSE`), distilled from Apple's WWDC talks.
