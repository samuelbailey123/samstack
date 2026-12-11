---
name: testing
description: "Prove a change with a check seen red on a planted break: a lint, a test or a loop on the real build. Use when proving a change or a bug fix, judging an existing test, or setting up hooks and loops."
---

# Testing: checks seen red

Every change is proven by a check **seen red**: run against a planted break, it failed for the reason it names, then passed once the code was restored. The PR quotes the break and the red output. This holds in client repos too, unless the client keeps their own rules. (The author, 2026-12-01; replaces "loops, not tests".)

## The rules

- **Every changed behaviour names its check.** One with none seen red gets one in the same PR.
- **Pick the kind by where the break shows, then by speed** (faster wins when two would go red):
  - **lint or hook** for a rule about the code or a command; its error names the fix;
  - **test** for logic one direct call reaches;
  - **verification loop** for what only the running product shows: a screen, wiring, stored or migrated data, the shipped artifact.
- **A check that stays green on its break** is fixed or deleted.
- **One behaviour, one check.** A check another surviving check out-reds is deleted in that PR; of two equal, the faster stays.
- **Existing checks meet the same bar.** One that asserts nothing or stays green on its break goes on sight. One pinned to internals is deleted once its behaviour has a check, not rewritten.
- **Core is proven on the real artifact:** auth, permissions, signing, the updater, billing, secrets and crypto, stored or migrated data each owe a loop through a CLI on a scratch home, whatever tests cover the logic.
- **CI and hooks get loops of their own** (below).
- **A correction becomes architecture, types or a lint before a test** (`samstack:code-quality`).
- **Coverage is a map, not a percentage.** Each check names the paths it proves; a line-coverage figure gates nothing.

## The flow in every repo

1. **Before the PR,** the author's pre-PR hook runs the lints, an incremental build of only what changed, and the checks whose paths the diff touches. Once it passes, the PR opens and merges: **PR CI gates nothing.** The PR names the evidence.
2. **After a merge,** `main`'s CI runs the lints, the build and about ten main-flow loops. Re-run a red one once to rule out a flake. Red again: land the fix forward at once in a new PR. Never revert.
3. **Nightly,** every test and loop runs, plus fuzzing: each loop's driver fed empty, huge, malformed and out-of-order input.

A check runs only what the change touches; one that does more or hangs is a bug in the check. A repo missing a piece of this flow gets it in its own small PR, from [the starter kit](../../kit/README.md) (pre-PR hook, lint runner, generic lints). Until a repo's hook maps paths to checks, run its existing tests before the PR as well.

## Loops

A loop is a script in the repo (usually `scripts/verify/`), run by one command, that every agent reuses. Each run:

1. **Reuses the build** via a flag such as `--bin <dir>`; it builds nothing itself.
2. **Makes a scratch home**: a fresh temp folder with its own data, config, ports and app identity. It refuses to start if any database, URL or credential points at production.
3. **Seeds made-up data** shaped like production's, through the product's own write path, awkward enough to exercise the change (an apostrophe, an empty list, enough rows to scroll).
4. **Launches the real artifact** through its shipping entry point and waits until it is usable.
5. **Drives only what changed** with stable handles (accessibility labels, roles, routes, arguments), never coordinates.
6. **Checks what a user sees,** and reads side effects back from a second view (CLI, API, stored row).
7. **Keeps evidence** in a named folder cleanup leaves alone.
8. **Cleans up** by the PIDs and paths it recorded, never by process name.

A step that can't pass reports FAIL; never loosen it to pass. A shipped app's kit is `launch`, `doctor`, `drive` and `cleanup` in `scripts/verify/`, plus a feature map (one file per user-facing feature: how to reach it, drive it, and what end state proves it). Before building a loop, read your kind in [references/loops-by-kind.md](references/loops-by-kind.md).

- The hook maps the diff's paths to checks via the feature map or a table, and runs only those.
- A diff that changes no behaviour owes the lints and the build; user-visible copy or an asset also owes one loop step showing it.
- Keep each worktree's build cache between runs. Cache the build, never a check's result.

## Evidence

Every run keeps: the revision plus dirty flag and the launched binary's digest; a log of each step with ok or FAIL and the time; for a screen, its accessibility outline or DOM text plus a settled picture; for stored data, the second-view read-back; for a bug fix, red before and green after. A claim rests on quoted text, counts or measurements, never a picture alone.

## Core loops on a scratch home

Every core operation is reachable from a CLI that takes a home folder (add the command if missing; it is product code). Good input succeeds; bad input fails closed:

- **Auth and permissions:** valid, expired and forged sessions, and a request for another user's resource.
- **Signing and the updater:** a correctly signed update, a tampered one, one from another key, and a downgrade. Only the first installs.
- **Billing:** a made-up customer through charge, refund, failed payment and retry in the provider's test mode; read-back totals match.
- **Secrets and crypto:** a round trip, a wrong key, truncated input; then grep the evidence folder for the secret, and any hit fails.
- **Stored and migrated data:** seed the old schema, migrate, read every row back, migrate again (idempotent), then roll back.

Keys, tokens and accounts are generated per run in the scratch home.

## Loops for hooks and CI

1. Make a throwaway repo in the scratch home (with a bare repo beside it as remote) or a detached worktree. It needs no go-ahead.
2. Commit one broken change per kind the check guards: lint violation, type error, failing loop, planted fake secret.
3. Run the hook or the job's own script: it exits non-zero and its message names the fix.
4. Commit a clean change: it passes and ran only what it touches.
5. Keep every transcript.

Read the hook's own exit code, not one through a pipe. A guard that errors refuses rather than passes ([lessons.md](lessons.md)). A one-off script owes `bash -n`, `shellcheck` or `py_compile`, one real or dry run, and a line in the PR.

## Review

- **A finding needs the command that proves it** and its output; a finding nobody ran is dropped. A "safe" claim names the one fact it rests on and runs code to prove it.
- TLA+ only where a flow shipped the same class of bug twice: `samstack:statechart`.
- A client's website gets a Lighthouse pass (accessibility, performance, SEO) before it ships and after a page change, scores in the PR.

## Reproduce before you fix

Replay every bug report on current `main` with the check that will prove the fix: still broken, that red run is the proof; already fixed, ship a build; can't reproduce, report the exact steps tried and what's missing.

## Figures a screen shows

For every number, status or time a UI or tool displays:
- Read its source of truth directly; never infer it from a neighbouring signal or match readings to owners by value.
- A reading that isn't live shows its age ("as of 3h ago"). Unknown shows "—", never 0 or a default.
- Before shipping, compare each figure with an independent reading (the vendor's UI or CLI, a second API, a hand calculation), record it in the PR, and ship only at 99% confidence.
- A limit that can block the user shows the window that actually binds, with its reset.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
