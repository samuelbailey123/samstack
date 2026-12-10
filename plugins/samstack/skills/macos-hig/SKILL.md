---
name: macos-hig
description: "Apple's Human Interface Guidelines for native Mac apps and their iPhone companions. Use when designing or reviewing a window, control, menu, app icon, brand element or Liquid Glass."
---

# macOS HIG

Apple's HIG as of 2026-11-06 (macOS 26 Liquid Glass, the June 2026 design principles, the October 2026 touch guidance for Mac), with press-reported macOS 27 changes marked unverified. The rules below are the ones that shape most screens. The references hold the numbers, tables and sources: read the one for what you are building before you build it.

| File | Read it for |
|---|---|
| [references/foundations.md](references/foundations.md) | Design principles, branding, colour, typography, layout, accessibility numbers, Dark Mode, motion, writing |
| [references/liquid-glass.md](references/liquid-glass.md) | Liquid Glass, materials, scroll edge effects, concentric shapes, control sizes, AppKit APIs, adoption checklist |
| [references/app-icons.md](references/app-icons.md) | App icon layers and Icon Composer, document and menu bar extra icons, standard action symbols, SF Symbols |
| [references/components.md](references/components.md) | Buttons, toggles, pop-ups, menus, text and search fields, lists and tables, tabs, progress, focus |
| [references/patterns.md](references/patterns.md) | Windows, sidebars, toolbars, the menu bar, alerts, sheets, popovers, settings, onboarding, notifications, shortcuts |

## Rules

- On Mac: more content, fewer nesting levels, less modality, and every command in the menu bar, including each toolbar item.
- Brand shows through content, voice, motion and one accent colour, which yields to the user's system accent unless that is Multicolor. Bars and sidebars stay uncoloured, with no logos in the chrome.
- Use semantic system colours. A custom colour needs light, dark and increased-contrast values.
- Body text is 13 pt SF Pro through system text styles, 10 pt at the smallest.
- Glass is for the floating control layer (toolbars, sidebars, menus, popovers) and comes from standard components, without glass on glass. Content stays on plain backgrounds or standard materials. Tint glass only for the one primary action.
- Standard controls at standard sizes (28x28 pt by default, 20x20 pt at the smallest), with no hard-coded heights. One or two prominent buttons per view, and a destructive button is not the default.
- Checkbox for one setting, switch for an emphasised or group setting, radio buttons for 2 to 5 choices, a pop-up beyond that.
- The window title names the current thing, not the app. Settings… sits in the App menu on Command-Comma, not in the toolbar.
- A menu bar extra uses a template symbol, opens a menu, is opt-in from Settings, and duplicates functions found elsewhere.
- Disable an unavailable menu item rather than hiding it. Undo beats a confirmation, and alerts are for decisions that matter now.
- Check light, dark, Increase Contrast, Reduce Transparency, Reduce Motion and the inactive window.

Source of truth: <https://developer.apple.com/design/human-interface-guidelines/> (each page's JSON is at `https://developer.apple.com/tutorials/data/design/human-interface-guidelines/<slug>.json`). Check a page's change log before relying on a rule for a new OS release.
