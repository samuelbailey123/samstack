# Deep modules

Reached from [`SKILL.md`](../SKILL.md). Use Ousterhout's deep/shallow and Feathers' seam vocabulary in designs and briefs; an interface includes invariants, ordering, error modes and config, not only the signature.

## Tests of a shape

- **Deletion:** if deleting the module makes the complexity vanish, it was a pass-through.
- **One adapter is a hypothetical seam, two are real.** Add a seam only where something varies, typically prod vs test.
- **The interface is the test surface.** Needing to test past it means the shape is wrong.

## Deepening shallow modules

| Dependency | Seam and test |
|---|---|
| In-process | Merge and test through the new interface. No adapter. |
| Has a local stand-in (embedded DB, in-memory FS) | Run the stand-in in tests; the seam stays internal. |
| Your own service over a network | A port: network adapter in prod, in-memory in tests. |
| A third party | Inject as a port; tests get a fake. |

Once tests exist at the new interface, delete the old tests on the shallow modules.

Adapted from codebase-design in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE`).
