---
name: apple-design
description: "Fluid motion on the web, from Apple's WWDC craft. Use when building or reviewing drag, swipe or sheet gestures, springs, interruptible transitions, translucent materials, or type tracking and leading."
---

# Apple design

An interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant. Springs do this because they are interruptible and velocity-aware. Where this skill and the project's existing design system disagree, the design system wins.

Read the reference for what you are touching:

- Anything that moves or responds to touch: [references/motion.md](references/motion.md), which has the spring values, velocity handoff, momentum projection and rubber-banding formulas.
- Translucent bars, sheets, scrims, blur: [references/materials.md](references/materials.md).
- Type scale, tracking, leading: [references/typography.md](references/typography.md).

## Reduced motion and transparency

Give each effect a gentler equivalent that still gives feedback, answering three separate settings:

- `prefers-reduced-motion: reduce`: short opacity cross-fades in place of slides, springs and parallax.
- `prefers-reduced-transparency: reduce`: solid surfaces, no blur.
- `prefers-contrast: more`: near-solid backgrounds with a contrasting border.

## Check it by feel

Build an interactive prototype before settling a gesture, since a static mock can't show it. Then replay the motion at 10% speed in the DevTools animation panel, where jumps and mismatched paths show up.

Adapted from [emilkowalski/skills](https://github.com/emilkowalski/skills/blob/main/skills/apple-design/SKILL.md) @ `85e8e2363b71` (MIT, see `LICENSE`), distilled from *Designing Fluid Interfaces* (WWDC 2018), *The Details of UI Typography* (WWDC 2020), *Designing Audio-Haptic Experiences* and *Principles of Great Design* (WWDC 2026).
