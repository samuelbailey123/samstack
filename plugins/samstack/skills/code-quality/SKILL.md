---
name: code-quality
description: "Standards for shipped code: design, types, logging, idempotency, lean repos, and repeated mistakes made into checks. Use when designing or writing non-trivial code, or after a correction."
---

# Code quality

## Design

- **Subtract before you add.** Delete dead paths, one-caller wrappers and single-implementation adapters before building on top.
- **Before a new module, interface or schema,** read what the change touches and sketch two shapes that differ in who owns state or where a seam falls. Pick the one where each piece of state has one owner, each task has one way, and callers know least; say why in the PR.
- **Add a seam only where something varies.** Needing to test past an interface means its shape is wrong. When a workaround shows up twice, redesign from the boundary.
- **An open-ended ask** ("make it better", "feels slow") is a clue: find the moment that got in the person's way, fix that, and repeat the same task to check it.

## Types

- Values sharing a primitive but meaning different things get their own brand or newtype. Variants are a tagged union or state machine, never a boolean beside optional fields.
- Parse external data once at the boundary into the domain type; nothing inside re-validates. Derive types from the schema that owns the shape.
- TypeScript: [eslint-samstack.mjs](../../kit/typescript/eslint-samstack.mjs) refuses `as`, `any`, `!`, `@ts-` suppressions and a switch that misses a case. A repo without it gets it from [the starter kit](../../kit/README.md).

## House rules

- **No comments.** Names, types and structure carry the meaning. The kit's `no-comments` lint says what may stay (licence, vendor quirk with link, formatter directive).
- Stubs, fallbacks and made-up data stay in verification loops, never in production code.
- **Idempotency.** Code and commands converge however many times they run and wherever the last run stopped: read current state, diff against the goal, apply the difference. Leftovers (locks, temp files, claimed jobs) are recognisable as stale by the next run; write to a temp path and rename. Concurrent writers each get their own file, key or branch, merged where read; two workers writing their own fields of one `state.json` is still shared mutation. Serialise structurally (a lockfile, one writer, compare-and-swap) only when one shared target is a real invariant; instructions are not concurrency control. The test: what if this runs twice, or the last run crashed at each possible point? Where something isn't idempotent, say so and offer an idempotent alternative.
- **Logging.** Every error and caught exception, every external, network, database or process call, and every significant state change is logged with structured context (timestamp, identifiers, outcome) at the right level: DEBUG flow, INFO operations, WARN recoverable, ERROR failures. Use JSON or key-value where the surface allows. Entry and exit tracing belongs only at service, request and CLI boundaries.
- Logs never carry secret, token, credential or PII values.

## Keep the codebase worth copying

Agents copy the nearest example. One correction is enough: make the next one impossible at the highest level that works (one supported way, then types, then a lint whose error names the fix, then a test or loop, docs last), and prove the check fails on the real mistake. To sweep a repo's history for repeat mistakes, follow [references/correct.md](references/correct.md).

- Fix the root cause, migrate callers and delete the old way in the same PR. A timer, retry or sleep that hides an architecture clash is not a fix.
- After two fixes on one premise fail the same check, prove the premise directly before a third.
- Where a pattern is already common, a new lint fails only new occurrences, then the old ones are cleaned up.

## Lean repos

- **The root** holds only what the toolchain requires, a short current README, CONTRIBUTING, CHANGELOG, licence, and dot-configs a tool reads. Other docs go in `docs/`.
- **No CLAUDE.md, AGENTS.md or GEMINI.md** written by hand in a repo; CONTRIBUTING and its enforcing files say how to change, test and merge. A block a tool writes stays: commit the one `next dev` puts in AGENTS.md.
- **A committed script stays only if something calls it:** CI, a hook, the release, or CONTRIBUTING.
- **Before removing or moving anything,** find every import, script, CI job, hook, doc and link that uses it, and update each.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
