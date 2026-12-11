---
name: architect
description: "Sketch types, signatures and module boundaries before code. Use for 'design this', placing a seam, deepening shallow modules, or before adding a module, interface or schema; not for a mechanical edit."
---

# Architect

Adapted from pstack's architect ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

1. **Read every system the change touches:** callers, stored data, other services, config, docs.
2. **Sketch two shapes** as types, signatures and boundaries. They differ in who owns state or where a seam falls, not in naming.
3. **Pick the one where each piece of state has one owner, each task has one way, and callers know least.** One line on why it won goes in the PR or ticket.
4. **When the code fights a boundary, or a workaround shows up twice,** redesign from the boundary.

Seams and merging shallow modules: [references/deep-modules.md](references/deep-modules.md). Contested or one-way-door design you can't rank without seeing built: `samstack:arena`. A multi-part change where the design is the playbook: `samstack:figure-it-out`.
