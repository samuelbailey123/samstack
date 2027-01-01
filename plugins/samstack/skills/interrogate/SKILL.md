---
name: interrogate
description: Review of changes to permissions, sensitive data, build automation, recovery and state transitions.
---

# Reviewing a change

The diff against the merge base describes a branch. A merge's first-parent diff shows what reached the target. The project's documented behavior defines the expected result.

| Area | Cases worth distinguishing |
|---|---|
| Input | Empty and missing values, bounds, encodings, unusually large inputs |
| State | Simultaneous writes, duplicate events, reordered delivery, interrupted writes |
| Access | Which users can see each resource, which credentials are needed, what leaves the process in logs or artifacts |
| Recovery | Dependency failures, partial migrations, restarts, stale locks and cached failures |

Scratch data and disposable test credentials isolate a check from production. A comparison with the previous version on identical inputs separates regressions from existing problems.

Adapted from pstack's interrogate in [cursor/plugins](https://github.com/cursor/plugins), MIT, Copyright (c) 2026 Lauren Tan. See `LICENSE`.
