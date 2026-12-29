---
name: testing
description: "Prove a change with a check seen red on a planted break, and vet a measured number. Use when proving a change or bug fix, judging a test, setting up hooks or loops, or reporting a benchmark."
---

# Testing: checks seen red

Every change is proven by a check **seen red**: run against a planted break, it failed for the reason it names, then passed once the code was restored. The PR quotes the break and the red output. A check already seen red only needs running, so a routine change stays quick.

- **Pick the kind by where the break shows, then by speed:**
  - **lint or hook** for a rule about the code or a command; its error names the fix;
  - **test** for logic one direct call reaches;
  - **verification loop** for what only the running product shows: a screen, wiring, stored or migrated data, the shipped artifact.
- **One behaviour, one check.** Delete a check that stays green on its break, asserts nothing, is pinned to internals, or proves only what a better one already does. Coverage figures gate nothing.
- **Core is proven on the real artifact:** auth, permissions, signing, the updater, billing, secrets and crypto, stored or migrated data each owe a loop on a scratch home, whatever tests cover the logic. Good input succeeds; expired, forged, tampered, truncated or another user's input fails closed.
- **Reproduce a bug before fixing it,** on current `main`, with the check that will prove the fix. Already fixed: ship a build. Can't reproduce: report the steps tried and what's missing.

## The flow in every repo

1. **Before the PR,** the pre-PR hook runs the lints, an incremental build, and only the checks whose paths the diff touches. Once it passes, the PR opens and merges.
2. **After a merge,** `main`'s CI runs the lints, the build and about ten main-flow loops. Re-run a red one once to rule out a flake. Red again: land the fix forward at once in a new PR. Never revert.
3. **Nightly,** every test and loop runs, plus fuzzing.

A repo missing a piece gets it in its own small PR, from [the starter kit](../../kit/README.md). Until its hook maps paths to checks, run its existing tests before the PR.

## Loops

A loop is a script in the repo (usually `scripts/verify/`) that every agent reuses. Read your kind in [references/loops-by-kind.md](references/loops-by-kind.md) before building one. Each run:

1. Reuses the build, and makes a scratch home with its own data, config, ports and app identity. It refuses to start if any database, URL or credential points at production.
2. Seeds made-up data shaped like production's, through the product's own write path, awkward enough to exercise the change.
3. Launches the real artifact and drives only what changed, by stable handles (labels, roles, routes), never coordinates.
4. Checks what a user sees, and reads side effects back from a second view (CLI, API, stored row).
5. Keeps evidence: revision and dirty flag, each step's ok or FAIL, the read-back, and a settled picture for a screen. A claim rests on quoted text or counts, never a picture alone.
6. Cleans up by the PIDs and paths it recorded, never by process name.

A step that can't pass reports FAIL; never loosen it to pass.

## Numbers

**A figure a screen shows** comes from its source of truth, never a neighbouring signal. Compare it with an independent reading before shipping. One that isn't live shows its age; unknown shows "—", never 0.

**A number you measured** may have measured something else. Before reporting it, rule out:

- errors counted as fast results, cached or skipped work, or work that never ran inside the timed region;
- an untuned side: every side runs as production does (release build, pools, indexes, warm caches);
- noise: at least 5 runs per side, alternating A, B, A, B, on a machine whose load you checked. Report the median and range; a gap inside the spread is no difference;
- a piece too small to matter: report it as a share of what the user waits on.

Name the limiter with a profiler. If you can't, the result is inconclusive.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
