---
name: code-quality
description: Samstack lint rules, data boundaries, concurrent writes and recurring defects.
---

# Code quality

The [starter kit](../../kit/README.md) documents available checks. Repository configuration determines which are active. The [TypeScript rules](../../kit/typescript/eslint-samstack.mjs) cover assertions, suppressions and exhaustive switches.

- Distinct ID types prevent mix-ups between values with the same representation. Tagged unions model valid combinations of state and data. Parsing at a boundary gives callers a validated type.
- Atomic replacement prevents partial reads. Two writers replacing one file can still discard each other's updates. Separate keys, a single writer, a lock or a version check address different kinds of contention.
- Retrying after losing a response can repeat a completed operation. A stable operation ID and stored outcome let the caller recover its result.
- Structured logs can correlate operations by identifier and outcome without storing credentials or personal data.

[Recurring defects](references/correct.md) · [Implementation notes](lessons.md)
