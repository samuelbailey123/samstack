---
name: code-quality
description: "Standards for shipped code: no comments, logging, idempotency, lean repos, and turning a repeated mistake into a check. Use when writing non-trivial code, adding or moving files, or after a correction."
---

# Code quality

## Design

**Subtract before you add.** Delete dead paths, one-caller wrappers and single-implementation adapters before building on top. Before adding a module, interface or schema, call the Skill tool with "samstack:architect".

## Types and shape

- Values sharing a primitive but meaning different things get their own brand or newtype. Variants are a tagged union or state machine, never a boolean beside optional fields.
- Parse external data once at the boundary into the domain type; nothing inside re-validates. Derive types from the schema that owns the shape.
- A new reader should be able to say where X comes from and what can change it in under 30 seconds.

`samstack:typescript` holds the TypeScript form.

## House rules

- **No comments.** Names, types and structure carry the meaning. The [starter kit's](../../kit/README.md) `no-comments` lint refuses a new one and says what may stay (licence, vendor quirk with link, formatter directive).
- Stubs, fallbacks and made-up data stay in verification loops, never in production code.
- **Idempotency.** Code and commands converge however many times they run and wherever the last run stopped: read current state, diff against the goal, apply the difference. Leftovers (locks, temp files, claimed jobs) are recognisable as stale by the next run; write to a temp path and rename. Concurrent writers each get their own file, key or branch, merged where read; two workers writing their own fields of one `state.json` is still shared mutation. Serialise structurally (a lockfile, one writer, compare-and-swap) only when one shared target is a real invariant; instructions are not concurrency control. The test: what if this runs twice, or the last run crashed at each possible point? Where something isn't idempotent, say so and offer an idempotent alternative.
- **Logging.** Every error and caught exception, every external, network, database or process call, and every significant state change is logged with structured context (timestamp, identifiers, outcome) at the right level: DEBUG flow, INFO operations, WARN recoverable, ERROR failures. Use JSON or key-value where the surface allows. The goal is any issue diagnosable from logs alone; entry and exit tracing belongs only at service, request and CLI boundaries.
- Logs never carry secret, token, credential or PII values. Audit entries reference targets by path, not payload.

## Keep the codebase worth copying

Agents copy the nearest example. One correction is enough: make the next one impossible at the highest level that works (one supported way, then types, then a lint whose error names the fix, then a test or loop, docs last), and prove the check fails on the real mistake. To sweep a repo's history for repeat mistakes, follow [references/correct.md](references/correct.md).

- Fix the root cause, migrate callers and delete the old way in the same PR. A timer, retry or sleep that hides an architecture clash is not a fix.
- After two fixes on one premise fail the same check, write the premise down and prove it directly before a third.
- APIs that take nuance (React `useEffect`, imperative timers, raw threading) are banned in product code by a lint, behind one sanctioned wrapper.
- An architectural boundary (main vs renderer, UI vs engine) is a directory, and an import across it fails a lint.
- Where a pattern is already common, a new lint fails only new occurrences, then the old ones are cleaned up.

## Lean repos

- **The root** holds only what the toolchain requires, a short current README (no ASCII art), CONTRIBUTING, CHANGELOG, licence, and dot-configs a tool reads. Other docs go in `docs/`.
- **No CLAUDE.md, AGENTS.md or GEMINI.md** in a repo. CONTRIBUTING and its enforcing files say how to change, test and merge.
- **Each platform's app sits under one parent** (`mobile/android`, `mobile/ipad`).
- **A committed script stays only if something calls it:** CI, a hook, the release, or CONTRIBUTING.
- **Old code is replaced, not kept beside the new**; delete the old way in its own small PR.
- **Before removing or moving anything,** find every import, script, CI job, hook, doc and link that uses it, update each, and prove the build or loop still runs.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
