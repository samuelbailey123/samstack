---
name: code-quality
description: "Standards for shipped code: types, errors, logging, idempotency, corrections as checks, lean repos. Use when writing non-trivial code, adding logging, fixing a repeat mistake, or adding or moving files."
---

# Code quality

## Design

**Subtract before you add.** Delete dead paths, one-caller wrappers and adapters with no second implementation before building on top. Leave the code simpler than you found it.

For the vocabulary of *how* to shape a module (depth, seam, adapter, leverage, locality), use a codebase-design skill if you have one. Before a build that adds a module, an interface or a schema, sketch the shape first: call the Skill tool with "samstack:architect".

## Types and shape

- **Make the compiler reject the bad state.** Two values that share a primitive but mean different things get their own types (a brand or newtype). Variants are a tagged union or a state machine, not a boolean beside optional fields. A second boolean that has to stay in sync with the first, or an if/else chain that grows by one more branch, says the model is wrong: reach for a map, registry or reducer. Keep boring code where the shape is clear, local and unlikely to grow.
- **Parse at the boundary, trust inside.** Data crossing in (CLI args, config, environment, network, database rows) goes through one parse that returns the domain type, and nothing inside re-validates it. Derive a type from the schema that owns the shape instead of hand-writing a twin. Business logic lives in pure functions, the shell that calls them stays thin, and transport and framework types stay out of the public surface.
- **Get the data shape right before the logic.** Define the core types first, trace every access pattern, and pick the structure for the dominant one. Before two actors share state, ask what happens if one changes it under the other. If the answer is not "nothing", isolate it (see Idempotency).
- **Keep reader load low.** It has two axes: layers between a question and its answer (the rule above removes the ones that only forward), and mutable state the reader has to hold. Narrow its scope (returns over mutation, locals over fields, derive instead of sync) and name an invariant once, at the boundary. A new reader should say where X comes from and what can change it in under 30 seconds.

`samstack:typescript` holds the TypeScript form of these.

## Standards

- Structured error handling with specific failure modes. Verify preconditions before an irreversible operation, where a wrong guess can't be undone. Long-running operations get a timeout and cancellation.
- **No comments.** Names, types and structure carry the meaning. The [starter kit's](../../kit/README.md) `no-comments` lint refuses a new one and says what stays.
- File and path operations verify existence and permissions first.
- Production code runs on real data and verifiable evidence: stubs, fallbacks and made-up data stay in verification loops.
- **Idempotency**: favour code and commands that converge to the right state however many times they run and wherever the last run stopped. Where a solution isn't idempotent, say so explicitly and offer an idempotent alternative.
  - Derive each step from the state that exists, not from what the previous run meant to do: read the current state, compare it to the goal, apply only the difference.
  - Whatever a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) is recognisable as stale by the next run, so a crash mid-run doesn't wedge the one after it, by evidence that holds wherever the last run stopped. Write to a temporary path and rename it into place.
  - Concurrent writers: first give each its own file, key or branch and merge where the state is read, because two workers writing their own field of one `state.json` is still shared mutation. Serialise structurally (a lockfile, one writer, compare-and-swap) only when one shared target is a real invariant. Instructions are not concurrency control.
  - The test: what if this runs twice, or the last run crashed at each possible point? If the answer depends on what was left behind, add a reconciliation step.

## Keep the codebase worth copying

Agents copy the nearest example, so a workaround, deprecated path or dead code left standing becomes the pattern. One correction is enough: make the next one impossible at the highest level that works (one supported way, then types, then a lint, then a test or loop, docs last), prove the check fails on the real mistake, and cut the prose to a pointer at it. In practice:

- Fix the root cause, migrate the callers and delete the old way in the same PR. A timer, retry or sleep that hides an architecture clash leaves the clash in place and makes it harder to find.
- When two fixes resting on one premise have failed the same check, write that premise down and prove it directly, with a loop or a probe, before trying a third.
- An API that takes nuance to use well (React `useEffect`, imperative timers, raw threading) is banned in product code by a lint, behind one sanctioned wrapper.
- A boundary the architecture relies on (main vs renderer, UI vs engine) is a directory, and an import across it fails a lint or dependency check.
- A new lint's error names the file, type or function to use instead. Where the pattern is already common, fail only on new occurrences, then clean up the old ones.

## Lean, AI-forward repos

Every repo holds only what it needs, laid out so an agent finds the one right example first. Lean doesn't cost quality: a check, a loop, or a doc that an agent needs stays.

- **The root** holds only:
  - what the toolchain requires;
  - a short, current README;
  - CONTRIBUTING, CHANGELOG and licence notices;
  - the dot-configs a tool really reads.

  Every other doc goes in `docs/`.
- **No CLAUDE.md, AGENTS.md or GEMINI.md.** CONTRIBUTING and the files that enforce it say how to change, test, push and merge the repo. An agent reads those first.
- **Each platform's app sits under one clear parent**, such as `mobile/android` and `mobile/ipad`. Scattered across the root, they hide which files belong to which app.
- **A committed script stays only if something calls it:** CI, a hook, the release, or CONTRIBUTING. Anything else is deleted.
- **Agent scratch is gitignored** (`samstack:git`).
- **The README has no ASCII art and no stale sections.** A section that no longer matches the code is fixed or cut in the PR that finds it.
- **Old code is replaced, not kept beside the new.** Where an area has an old way and a new way, the agent working there deletes the old one in a small PR of its own.
- **Before removing or moving anything,** find everything that uses it: imports, scripts, CI, hooks, docs and links. Update each one, then prove the build or loop still runs.

## Observability

Every error and caught exception, every external/network/DB/process call, every outcome-affecting branch, and every significant state change is logged with structured context (timestamps, identifiers, outcomes), at the right level:

| Level | For |
|---|---|
| DEBUG | flow |
| INFO | operations |
| WARN | recoverable |
| ERROR | failures |

Structured (JSON or key-value) where the surface allows it. Entry/exit tracing belongs at the service, request and CLI boundaries of long-lived deliverables — in a throwaway script, a trivial helper or a hot loop it buries the signal instead. Frontend logs errors and key user-flow events; render and lifecycle output drowns them.

**Secret, token, credential and PII values are redacted or omitted from every log.**

The goal: any issue diagnosable from logs alone.

**Logging vs auditing**: in-code logs diagnose the running program; an audit trail records who changed what, across sessions. Secrets and PII belong in neither, and audit entries reference targets by path rather than payload, so the trail can't leak what it records.

## Lessons

Past mistakes in this area, one line each: [`lessons.md`](lessons.md). Grep it for the tool or symptom in front of you.
