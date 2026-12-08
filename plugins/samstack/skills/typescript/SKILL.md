---
name: typescript
description: "TypeScript conventions: make illegal states unrepresentable, parse external data into named types, no casts. Use when reading or editing any .ts or .tsx file."
paths: ["**/*.ts", "**/*.tsx"]
---

# TypeScript

The lint holds the mechanical rules: [eslint-samstack.mjs](../../kit/typescript/eslint-samstack.mjs) refuses `as` (`as const` passes), `any`, `!`, `@ts-` suppressions, inline lint disables and a switch that misses a case. A repo without it gets it from [the starter kit](../../kit/README.md).

The shape rules in [code-quality](../code-quality/SKILL.md) apply. In TypeScript: variants are a union on a `kind` literal, a brand comes from a verifying type guard (`input is AgentId`), external data is `unknown` until the repo's schema library parses it, and its type is inferred from that schema.

Adapted from pstack's typescript-best-practices skill ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.
