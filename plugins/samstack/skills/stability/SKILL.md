---
name: stability
description: Change safety, blast radius, resilience, and disk. Use before deploying, restarting, or reconfiguring anything running, or when a service is degraded.
---

# Stability

Availability is a release criterion. A change is not done if it leaves a user-facing surface degraded, and "the tests were green" is no defence: verify what actually ships.

## Change safety

- **Prefer additive and backward-compatible.** Migrations go expand → migrate → contract rather than in-place destructive, so the old code keeps working mid-deploy. A new path behind a flag beats editing the live one.
- **Verify the artifact, not the harness.** Where the build bundles, inlines or resolves differently than the tests do (esbuild externals, Vercel env inlining, streaming behaviour), build and boot the real artifact before shipping. Green unit tests have shipped a dead prod twice. A verification loop launches that artifact (`samstack:testing`).
- **Health-check before and after** any change to a running system, and capture the before-state so "it was already broken" is provable. Re-check after a settling delay: a status read seconds after a signal proves nothing.
- **A rollback plan counts only once exercised** — dry-run or self-test. State the rollback path before a risky change.
- **Pin versions.** Keep preview and beta tooling off release and deploy paths. Upgrades are deliberate.
- **Dependencies are chosen, not collected.** Lockfiles are committed. A new dependency gets a look at its maintenance, use and licence first, and CI runs the ecosystem's audit (`npm audit`, `pip-audit`, …).

## DNS and domains

A DNS, nameserver or registrar change reaches every client of the domain at once and undoes slowly, so before one: export the current zone (the export is the rollback), lower the record's TTL ahead of time where you can, then make the change and check it with `dig` against the authoritative nameservers and a public resolver (`@1.1.1.1`). State the rollback before you start.

## Blast radius

- **Enumerate dependents before touching shared infrastructure** — a host, a runner label, a database, a secret. One "what uses this?" beforehand beats an outage after.
- **Config shared by N services changes on all N atomically**, with a coordinated redeploy. A secret rotated on one service of three is an outage that presents as something else.
- **Diagnose before recycling.** A restart, kill or redeploy is a remedy after the root cause is named, not a first resort, since it erases the evidence. Scope lifecycle commands to exact targets (PIDs filtered by age or parent, not a broad name pattern that also matches other people's processes) and check what else matches first.
- **Separate contention from capacity before scaling.** Look for starvation, lock contention and concurrency caps first; adding capacity to a contended system changes nothing.
- **Find the one fact the change is safe because of, and run it.** A caller list is a grep away; the job is the breakage grep won't show. Most risky-looking changes are safe because of a single fact ("this call only drops cache entries that are already dead"). Prove that fact with a script that imports the library the app ships and calls the function you worry about, not with a writeup, which reads as convincing whether or not it is true.
- **Say how sure you are**, and get each fact as far down this ladder as is cheap: you said so (worthless alone); you pointed at the line (a real `file:line`, or the dependency's own source); you walked the failure step by step and it never reaches; you ran a script that calls the real code and fails loud if you are wrong; you reproduced it in the running app. Write an unproven fact as unproven.
- **Look where grep stops.** Read the source of what you call, its pinned version and any local patch. Work out when things run (microtasks, teardown, unmount). Follow what a symbol search misses: the JSON an API returns, a database column, a wire format another language reads, a feature flag, code three hops downstream.

## Runtime resilience

- **Retry transient dependency failures** with bounded, jittered backoff. Keep a degraded result out of caches and storage, where it would outlive the outage.
- **Bound everything that can grow.** Batch unbounded deletes, set client timeouts shorter than the platform's limit, keep work inside the execution window.
- **Silent failure is an outage.** Every degradation path emits a signal that actually pages, and the alerting survives the failure that triggers it (a heartbeat gated on `if: success()` is not a heartbeat).

## Disk is a shared resource

Developer tooling reclaims nothing on its own. An iOS worktree accretes gigabytes it won't free (DerivedData, `Packages/*/.build`, `node_modules`). Simulator *devices* are worse and invisible in worktree accounting: on one dev Mac they filled the volume to under a gigabyte free. ENOSPC then failed builds and test runs, presenting as phantom code errors that cost more time than the disk did.

- **Check before fanning out**: `df -h /System/Volumes/Data`. Under ~50 GB free, reclaim first or reduce concurrency.
- **Simulators are the biggest and least obvious.** Delete devices for runtimes nothing targets. `xcrun simctl delete` takes device UDIDs or names, `unavailable` or `all`; a runtime identifier fails with `Invalid device`, so enumerate UDIDs from `simctl list devices -j`. `xcrun simctl erase <udid>` reclaims a bloated in-use device.
- **DerivedData is fully regenerable**, but scope deletion to the project unless the user agrees to a machine-wide purge.
- **A merged worktree is garbage.** Remove it by name once its branch is merged and on the remote: `git worktree remove <path>`, then `git branch -d <branch>`. `git worktree prune` clears entries whose folders are gone. `git worktree remove` refuses a tree with uncommitted changes; that refusal is the check, so leave it standing.
- **Another agent's worktree is off limits** whatever its state; check who is live before removing a tree you did not create.

Sweep before ending a session that spawned worktrees, and report what was freed.

## Lessons

Past mistakes in this area, one line each: [`lessons.md`](lessons.md). Grep it for the tool or symptom in front of you.
