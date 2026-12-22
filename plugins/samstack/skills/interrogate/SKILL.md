---
name: interrogate
description: "Adversaries try to break a change or design; only findings proven by a run survive. Use for the post-merge security pass, or 'tear this apart', 'stress test this', 'find blind spots'."
---

# Interrogate

Adversaries attack a change or design; a finding survives only when a run proves it. Report findings; fixing is the caller's job. Adapted from pstack's interrogate ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

## Frame

Scope is what the user names, else the change's diff from its merge base through the working tree, or for a merged change, its merge's diff. Restate the intent (what it is for and should not do) from the message, commits and PR; ask the user only if it's unclear. Say in it what the system deliberately collects, stores and shows, so designed behaviour isn't reported as a leak.

**The post-merge security pass** is this skill run on a merged change that adds or rewrites auth, billing, secrets, signing, CI and hooks, migrations or crypto code, as the last step of that work. It is not a PR gate, and a change that only deletes code skips it.

## Fan out

For a small change, work the angles below yourself. Otherwise launch three adversaries (two minimum) together as `general-purpose` agents with `isolation: "worktree"`, copying uncommitted changes into each, counted against the owner's session cap, with `model` varied where offered. One angle each:

- **Input:** empty, huge, malformed, out-of-range, off-by-one, encoding.
- **State and order:** concurrency, retries, repeats, out-of-order and partial runs, restarts mid-operation.
- **Abuse and trust:** another user's resource; a forged or expired credential; a hostile value reaching a shell, query, page or URL; a secret or personal detail in a public file, log or client bundle.
- **Failure and recovery:** a dependency down, slow or wrong; a rollback; a half-applied migration.

Each gets the scope, the intent, its angle and this brief:

> Break this change. Prove each finding with a run against the real code: a repro script, or command output that shows the wrong behavior, on made-up data and throwaway keys. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree and leave commits, pushes and PRs to the caller, who decides what lands. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run: style, naming, structure, and risks that need a future change to matter. A hole that was there before the change is a finding too. No findings is a valid result.

## Verify

Rerun every finding's command yourself. Keep it only if the output shows a failure that breaks the intent; merge shared root causes; the verdict is the union across adversaries. Remove adversary worktrees by name.

## Output

- **Intent:** the restatement.
- **Findings:** command, output, how it breaks the intent, which adversaries found it; or "no verified findings".
- **Dropped:** per adversary, the count and why.

Each verified finding is fixed in the work that found it, severe ones before anything else ships, with the repro as its red-then-green loop, or dropped; none is filed for later. The reply opens with the count of verified findings.
