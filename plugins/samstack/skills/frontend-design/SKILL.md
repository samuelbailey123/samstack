---
name: frontend-design
description: "Design and build web interfaces that are simple, obvious to use and checked rendered. Use when creating or restyling a page, component or web app, or showing someone design options."
---

# Frontend design

## Show it rendered

When a visual decision needs showing or choosing, build it with the real tokens, fonts and components, because nobody can judge a design from an ASCII wireframe or a description of it. When a style is described only by feel, get one example first. Show alternatives side by side when the user wants a choice.

## Greenfield or in a system

If the project already has tokens, fonts or a component library, read them first and extend them: a second aesthetic beside the first reads as a bug. With nothing there, set a design language that fits what the product is for and how it should feel.

## Design

- Each element earns its place, and the primary action is evident without instructions. Simple is not sparse: add the context that removes a guess.
- Finish each state: hover, focus, active, empty, loading and error.
- Start from `system-ui` and take another face for a reason you can name. Arial, Inter, purple-on-white gradients and stock layouts mark a design nobody chose.
- For anything a user drags or swipes, and for materials and type tracking, call the Skill tool with "samstack:apple-design".

## Verify before done

Code that reads right often renders wrong, so screenshot the key states and check:

- light and dark on each surface, including overlays and inverted buttons;
- a mobile viewport with device emulation, since a narrowed desktop window keeps the pointer and misses the touch layout;
- WCAG AA contrast against the actual background, visible focus, and `prefers-reduced-motion`;
- no console errors.

Adapted from the `frontend-design` skill in [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (Apache License 2.0, see `LICENSE.txt`), rewritten around simplicity, obvious interaction, accessibility and verification.
