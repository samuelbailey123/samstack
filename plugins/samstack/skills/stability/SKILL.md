---
name: stability
description: Change safety, blast radius, resilience, and disk. Use before deploying, restarting, or reconfiguring anything running, or when a service is degraded.
---

# Stability

A change is not done if it leaves a user-facing surface degraded; verify what actually ships.

## Change safety

- **Verify the artifact, not the harness.** Where the build bundles or resolves differently from the tests, build and boot the real artifact. Green unit tests have shipped a dead prod twice.
- **Health-check before and after** a change to a running system, and re-check after a settling delay; a read seconds after a signal proves nothing.
- **A rollback plan counts only once exercised.**
- **Before a DNS, nameserver or registrar change,** export the zone (it is the rollback), lower the TTL ahead, then check against the authoritative nameservers.

## Blast radius

- **Enumerate dependents** before touching a shared host, runner label, database or secret. Config shared by N services changes on all N at once; a secret rotated on one of three is an outage that looks like something else.
- **Scope lifecycle commands to exact targets** (PIDs filtered by age or parent, never a broad name pattern).
- **Separate contention from capacity** before scaling.
- **Find the one fact the change is safe because of, and run it** against the real code. Write an unproven fact as unproven.
- **Look where grep stops:** the dependency's pinned source, teardown order, JSON shapes, DB columns, wire formats, flags.

## Runtime resilience

- Keep a degraded result out of caches and storage, where it outlives the outage.
- Client timeouts shorter than the platform's limit; batch unbounded deletes.
- Every degradation path emits a signal that pages, and alerting survives the failure it reports (a heartbeat gated on `if: success()` is not a heartbeat).

## Disk

ENOSPC shows up as phantom code errors, and dev tooling reclaims nothing. Under about 50 GB free, reclaim before fanning out:

- **Simulators** are the biggest and least visible. `xcrun simctl delete` takes UDIDs, not runtime identifiers; get them from `simctl list devices -j`.
- **DerivedData:** scope deletion to the project unless the user agrees to a machine-wide purge.
- **Merged worktrees:** remove your own by the rule in `samstack:git`, "Worktrees".

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
