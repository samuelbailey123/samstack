---
name: stability
description: Change safety, blast radius, resilience, and disk. Use before deploying, restarting, or reconfiguring anything running, or when a service is degraded.
---

# Stability

A change is not done if it leaves a user-facing surface degraded; verify what actually ships.

## Change safety

- **Verify the artifact, not the harness.** Where the build bundles or resolves differently from the tests (esbuild externals, Vercel env inlining, streaming), build and boot the real artifact. Green unit tests have shipped a dead prod twice.
- **Health-check before and after** a change to a running system, capture the before-state, and re-check after a settling delay; a read seconds after a signal proves nothing.
- **A rollback plan counts only once exercised** (dry run or self-test).
- Keep preview and beta tooling off release and deploy paths.
- A new dependency gets a look at maintenance, use and licence; CI runs the ecosystem's audit.

## DNS and domains

Before a DNS, nameserver or registrar change: export the current zone (it is the rollback), lower the TTL ahead where you can, then check with `dig` against the authoritative nameservers and `@1.1.1.1`.

## Blast radius

- **Enumerate dependents** before touching a shared host, runner label, database or secret.
- **Config shared by N services changes on all N at once**, with a coordinated redeploy; a secret rotated on one of three is an outage that looks like something else.
- **Scope lifecycle commands to exact targets** (PIDs filtered by age or parent, never a broad name pattern), and check what else matches first.
- **Separate contention from capacity** before scaling.
- **Find the one fact the change is safe because of, and run it**: a script that imports the shipped library and calls the function you worry about, not a writeup. Rank each fact: you said so (worthless) < `file:line` < walked the failure < a script on the real code that fails loud < reproduced in the running app. Write an unproven fact as unproven.
- **Look where grep stops:** the dependency's pinned source and local patches, when things run (microtasks, teardown, unmount), JSON shapes, DB columns, wire formats, flags, code three hops downstream.

## Runtime resilience

- Keep a degraded result out of caches and storage, where it outlives the outage.
- Client timeouts shorter than the platform's limit; batch unbounded deletes.
- Every degradation path emits a signal that pages, and alerting survives the failure it reports (a heartbeat gated on `if: success()` is not a heartbeat).

## Disk

Dev tooling reclaims nothing. Simulator devices are the biggest and least visible: on one dev Mac they left under 1 GB free, and ENOSPC showed up as phantom code errors.

- **Before fanning out:** `df -h /System/Volumes/Data`. Under ~50 GB free, reclaim first or reduce concurrency.
- **Simulators:** delete devices for runtimes nothing targets. `xcrun simctl delete` takes UDIDs, names, `unavailable` or `all`; a runtime identifier fails with `Invalid device`, so take UDIDs from `simctl list devices -j`. `xcrun simctl erase <udid>` shrinks a bloated in-use device.
- **DerivedData:** scope deletion to the project unless the user agrees to a machine-wide purge.
- **Merged worktrees:** `git worktree remove <path>` then `git branch -d <branch>`; `git worktree prune` clears entries whose folders are gone. If `remove` refuses for uncommitted changes, leave it standing. Never remove another agent's worktree.

Sweep before ending a session that spawned worktrees, and report what was freed.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
