# Deep modules

Reached from [`SKILL.md`](../SKILL.md) when deciding what goes behind an interface and where the interface falls. A module is **deep** when a lot of behaviour sits behind a small interface, and **shallow** when the interface is nearly as complex as what it hides.

Use these words consistently, in the design and in any brief to another agent:

- **Module**: anything with an interface and an implementation, from a function to a slice across tiers.
- **Interface**: everything a caller has to know, including invariants, ordering, error modes, configuration and performance, not only the type signature.
- **Seam** (Michael Feathers): a place where behaviour can change without editing that place. It is where an interface lives.
- **Adapter**: a concrete thing that satisfies an interface at a seam.
- **Leverage** is what callers get from depth. **Locality** is what maintainers get: change and bugs land in one place.

## Tests of a shape

- **Deletion.** Imagine deleting the module. If the complexity vanishes, it was a pass-through. If it reappears in each caller, it earns its keep.
- **One adapter is a hypothetical seam, two are a real one.** Add a seam when something varies across it, typically between production and test.
- **The interface is the test surface.** Needing to test past it says the shape is wrong. Seams internal to the module stay private, even when its own tests use them.

## Deepening shallow modules

The dependencies decide how the merged module is tested.

| Dependency | Seam and test |
|---|---|
| In-process: pure computation, memory | Merge and test through the new interface. No adapter. |
| Has a local stand-in (an embedded database, an in-memory filesystem) | Run the stand-in in the tests. The seam stays internal. |
| Your own service over a network | A port at the seam: a network adapter in production, an in-memory one in tests. |
| A third party | Inject it as a port and give tests a fake. |

Once tests exist at the new interface, delete the old tests on the shallow modules rather than keeping both.

Adapted from codebase-design in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE`).
