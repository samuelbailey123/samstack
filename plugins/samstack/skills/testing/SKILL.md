---
name: testing
description: "Prove a change with a check seen red on a planted break: a lint, a test or a loop on the real build. Use when proving a change or a bug fix, judging an existing test, or setting up hooks and loops."
---

# Testing: checks seen red

Every change is proven by a check that has been **seen red**: run against a planted break, it failed for the reason it names. The check is a lint or hook, a test, or a verification loop, whichever is fastest and still goes red on the break. This holds in every repo you build, client repos included, unless the client keeps their own rules. (The author, 2026-12-01; it replaces "loops, not tests" of 2026-11-23.)

## The rules

- **Every changed behaviour names its check.** One with no check seen red gets one in the same PR.
- **Pick the kind by where the break would show, then by speed:**
  - **A lint or hook** for a rule about the code or a command: a banned call, an import across a boundary, a push to `main`. It runs with no build, and its error names the fix.
  - **A test** for logic one direct call reaches: parsing, a calculation, a sort, a state machine.
  - **A verification loop** for what only the running product shows: a screen, the wiring between parts, stored or migrated data, the shipped artifact.

  Where two kinds would both go red, the faster one is the check.
- **Seen red, or it doesn't count.** Plant the break in the code the check names: the unfixed bug, or a deliberate one (a wrong value, a skipped or doubled effect, a flipped condition). It fails for that reason, then passes once the code is restored; a check that has only ever been green may not test anything. The PR quotes the break and the red output. A check that stays green on its break is fixed or deleted.
- **One behaviour, one check.** A check is redundant when another check that stays goes red on every break it catches: delete it in that PR. Of two that catch the same breaks, the faster stays. A loop that also proves the wiring keeps one case of the behaviour, and the test carries the edge cases.
- **Existing tests and loops meet the same bar.** One that asserts nothing, or stays green on its planted break, goes on sight. One that fails when only the internals change is pinned to the implementation: delete it once its behaviour has a check rather than rewriting it, since a rewrite keeps the coupling. A test that is its behaviour's fastest check seen red stays.
- **Core is proven on the real artifact.** A change to auth, permissions, signing, the updater, billing, secrets and crypto, or stored or migrated data owes a loop through a CLI on a scratch home, whatever tests cover its logic.
- **CI and hooks are not core.** They get loops of their own (see "Loops for hooks and CI").
- **A past correction becomes architecture, types or a lint before it becomes a test or a loop.** See `samstack:code-quality`.
- **Coverage is a map, not a percentage.** Each check names the paths it proves, and a path no check names shows as unguarded. Lines run are not breaks caught, so a line-coverage figure gates nothing.

## The flow in every repo

1. **Before the PR,** a hook on the author's machine runs the lints, an incremental build of only what changed (a change to no compiled code builds nothing) and the change's checks: the tests and loops whose paths the diff touches. Once the hook passes, the PR opens and merges at once: PR CI gates nothing. The PR names the evidence, and review reads it, except for typos, docs, copy, lint fixes and assets.
2. **After a merge,** `main`'s CI runs the lints, the build and about ten main-flow loops. Re-run a red one once, so a flake reverts nothing. Red again: revert the merge at once, and the author re-lands it with the fix.
3. **Nightly,** every test and loop runs, plus fuzzing: each loop's driver fed generated input (empty, huge, malformed, out of order).

A check runs only what the change touches. A check that does more, or sits stuck, is a bug in the check: find where the time goes and fix that, keeping everything it proves. The first agent working in a repo that lacks a piece of this flow builds it, in its own small PR, starting from [the starter kit](../../kit/README.md): the pre-PR hook, the lint runner and the generic lints.

**Transition:** until a repo's hook maps paths to checks, run the repo's existing tests before the PR, beside the change's own check.

## What a test is

A test calls the product's code directly and compares the answer with one written by hand.

- It builds its input in the test and reads nothing shared: no network, clock, sleep or file outside its own temp folder.
- A test that needs a mock of the product's own parts to run is proving wiring: that break belongs to a loop.
- It checks what a caller gets back, not how the code got there, so a refactor leaves it green.
- Its expected values are written out by hand, because values computed by the code under test agree with any bug in it.

## What a loop is

A loop is a script in the repo, run by one command, that every agent reuses. `scripts/verify/` is the usual home. Each run:

1. **Reuses the build.** It takes the build the hook or the author already made, with a flag such as `--bin <dir>`. It leaves the build as it is and builds nothing itself, so a run takes seconds.
2. **Makes a scratch home.** That is a fresh temp folder holding the run's own data, config, ports and app identity, so two runs can't collide and nothing reads or writes a real user's data. It refuses to start if any configured database, URL or credential points at production.
3. **Seeds made-up data** shaped like production's and written through the product's own write path or CLI. The data is big and awkward enough to exercise the change: enough rows to scroll, a name with an apostrophe, an empty list. Made-up data stays out of production.
4. **Launches the real artifact** through its shipping entry point, and waits until it is usable, not merely up.
5. **Drives only what changed,** through the surface a user or caller touches. It uses stable handles (accessibility labels, roles, routes, command arguments, request paths) rather than coordinates, which break on any layout change.
6. **Checks the outcome a user sees,** and reads any side effect back from a second view: the CLI, an API, the stored file or row.
7. **Keeps evidence** in a named folder that cleanup leaves alone.
8. **Cleans up** only what the run started, by the PIDs and paths it recorded, not by process name, which matches other runs too.

Any harness can drive a loop: Playwright, XCUITest, a PTY, curl. What makes it a loop is the real build, made-up data, only the change, and kept evidence.

A loop is seen red like any other check. A step that can't pass reports FAIL with its evidence. Keep the step as strict as the behaviour it proves; loosening it to pass hides the bug.

To build a kit for a shipped app (launch, doctor, drive, evidence, cleanup and a feature map), or to audit one that may have drifted, give the repo `launch`, `doctor`, `drive` and `cleanup` scripts in `scripts/verify/`: `doctor` says why the app can't be driven, `drive` acts as a user does and keeps screenshots or output as evidence, and a short feature map beside them lists what to drive. Before building a loop, read the section for your kind of software in [references/loops-by-kind.md](references/loops-by-kind.md). It covers Mac and iOS apps, CLIs, web apps, services, and scripts and hooks, with a worked example.

## Verify only what changed

- Each test and loop names the paths it proves, in the feature map or a table the hook reads. The hook maps the diff's changed paths to checks and runs those, no others.
- A changed area with no check gets one in the same PR. The new check covers the changed behaviour, not the whole feature.
- A diff that changes no behaviour (docs, comments, config the build ignores) owes the lints and the build. Copy or an asset a user sees also owes one loop step that shows it.

## Incremental builds

- The hook builds once, incrementally, in the worktree's own build folder, and hands that build to every loop, so loops stay fast and test the same binary.
- Build only the targets the loops launch.
- Keep each worktree's build cache (DerivedData, `.build`, `target/`, `.next/cache`) between runs; cleaning it makes the next build slower, not faster.
- Cache the build, not the result. A loop runs every time, because a cached pass looks the same as a pass that never ran.

## Evidence

Evidence is what review reads instead of the diff. Every run keeps, in its named folder:

- the revision (the commit plus a dirty flag) and the digest of the binary it launched;
- one log of each step's command and output, and ok or FAIL with the time;
- for a screen, its accessibility outline or DOM text, and a picture taken after it settled;
- for stored data, the read-back from the second view;
- for a bug fix, the red run before the fix and the green run after.

A claim rests on text or numbers in the evidence, not on a picture alone: quote the text, count the rows, measure the geometry. A picture is for noticing a problem; a measurement is for claiming one.

## Core loops on a scratch home

Core is proven through a CLI on a scratch home, because a CLI is fast and scriptable, and has no screen to wait for.

- Every core operation is reachable from a CLI that takes a home or config folder. Where one isn't, add the command; it is product code, not a test.
- Each loop runs the operation on made-up data, with known good and known bad input. It checks that only the good input succeeds, and that the bad input fails closed:
  - **Auth and permissions:** a valid session, an expired one, a forged one, and a request for another user's resource.
  - **Signing and the updater:** a correctly signed update, a tampered one, one signed by another key, and a downgrade. Only the first installs.
  - **Billing:** a made-up customer through charge, refund, failed payment and retry, in the provider's test mode. The totals read back match.
  - **Secrets and crypto:** a round trip, a wrong key, and truncated input. Afterwards, grep the whole evidence folder for the secret; any hit fails the loop.
  - **Stored and migrated data:** seed the old schema with made-up rows, migrate, and read every row back through the new code. Migrate again to prove it is idempotent, then run the rollback.
- A loop generates its keys, tokens and accounts in the scratch home for that run, so a leak in its evidence costs nothing.
- Once an area's loops run in the hook, a core test that goes red only on breaks those loops also catch is deleted.

## Loops for hooks and CI

A hook or a CI job is proven by handing it a broken change and watching it refuse:

1. Make a throwaway repo in the scratch home (`git init`, with a bare repo beside it as its remote), or a detached worktree.
2. Commit a deliberately broken change of each kind the check guards: a lint violation, a type error, a failing loop, a planted fake secret.
3. Run the hook, or the CI job's own script, against it. It exits non-zero, and its message names the fix.
4. Commit a clean change, and check that it passes and ran only what that change touches.
5. Keep the transcript of every run as the evidence.

Read the hook's own exit code rather than one through a pipe, which reports the last command's. A guard that errors refuses rather than passes; the shell traps are in [lessons.md](lessons.md).

A one-off script nobody depends on owes less: `bash -n`, `shellcheck` or `py_compile`, one real or dry run, and a line in the PR saying how you checked it.

## Review reads evidence, not the diff

- A shipped app keeps a feature map: one file per user-facing feature, saying how to reach it, how to drive it, and what end state proves it works. The main-flow loops come from it.
- **A review finding needs the command that proves it,** a loop or repro command and its output. A finding nobody ran is dropped. A claim that a change is safe names the one fact it rests on, and runs code to prove it.
- Model checking (TLA+) earns its cost only where a flow has shipped the same class of bug twice. Call the Skill tool with "samstack:statechart" for it: it checks the model and draws each bug as a path through states.
- A client's website also gets a Lighthouse pass (accessibility, performance, SEO) before it ships and after a change to its pages, with the scores in the PR.

## Reproduce before you fix

A bug report, whether from crash reporting, a teammate or a user, is first replayed on current `main` with the check that will prove the fix:
- still broken: that check, red, is the fix's proof, and the fix turns it green;
- already fixed on main: the job is to ship a build, not a code change;
- can't reproduce: report the exact steps tried and what's missing.

## Merging on autopilot

When PRs land without a human reading them:
- **Before merge,** the change's checks run, and the PR carries their evidence. A review, where there is one, reads that evidence and doesn't hold the merge.
- **After merge,** the main-flow loops drive `main` again, as in the flow above. A loop that is still red on a second run reverts the merge at once, and the author re-lands it with the fix.
- **One correction is enough** to make a mistake a check (see `samstack:code-quality`).

## What reaches the screen

Run the verification; leave it out of the narration. Report the result, not the mechanism. Name a failure mode only when it is both likely and non-obvious, in one line.

## Figures a screen shows

For every number, status or time a UI or tool displays:
- Name its source of truth and read that directly, rather than inferring it from a neighbouring signal or matching readings to owners by value, which drifts silently.
- A reading that isn't live carries its age ("as of 3h ago"). Unknown renders as unknown ("—"), not 0 or a default, which a reader takes as a real value.
- Before shipping, compare each figure with an independent reading of the same fact: the vendor's own UI or CLI, a second API, or a hand calculation. Record the comparison in the PR, and ship at 99% confidence or don't ship.
- A limit or state that can block the user (rate limits, quotas, "blocked until") shows the window that actually binds, with its reset.

## Lessons

Past mistakes in this area, one line each: [`lessons.md`](lessons.md). Grep it for the tool or symptom in front of you.
