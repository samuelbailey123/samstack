---
name: swarm
description: "Fan workers out over independent slices and return one report. Use for a sweep across many files or repos ('do this for every X'), parallel audits, or races; not when inline or one script is faster."
---

# Swarm

Workers each take a slice; one report comes back. Adapted from pstack's swarm and build-the-lever ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

**A script comes first.** Beyond a couple of similar edits, write the smallest one that does or proves the job. Do the first unit by hand, then prove the script by rerunning it on that unit. It goes in the diff for the reviewer to rerun.

## Frame

1. State the done predicate and the report the swarm returns.
2. Enumerate every item first; each belongs to exactly one slice, and done means done equals enumerated.
3. Shape: partition, race N workers on one brief, or both. For a race, declare `first pass`, `rank all` or `best-of` before launch, and name each arm's `model`.
4. The owner's cap on live sessions counts leads and helpers. Above it, run waves; never cut slices to fit.
5. Writers get `isolation: "worktree"` and disjoint files. A brief that verifies or measures commits names the exact SHAs and the method, and the worker records both.

## Fan out

Launch each wave in one message as `general-purpose` agents with self-contained briefs: goal, scope, slice, how to verify, what to report. A recipe they share goes in one file they read and cannot edit. Reports are `PASS`, `ISSUES` (every provable issue, not just the first) or `BLOCKED`, each with evidence. Workers leave git to you.

## Aggregate

Drop a result missing its SHAs and method and relaunch once; a second miss is a gap, not a pass. Every enumerated item needs a result. Name a blocked slice with its unblocking question while the rest finishes.

## Land and report

Each slice's changes land in the one piece of work's PRs, one commit per slice, each proven by the loops it touches. An unfixed finding is dropped, never filed for later.

Report answer first, how many enumerated items passed, then a result table, one-line issues, gaps and dropouts, and the race rule if used.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
