---
name: figure-it-out
description: "Design a playbook when no narrower skill fits, then run it with an audit trail. Use for 'figure it out', 'handle this end to end', a large migration, or work reviewed after stepping away."
---

# Figure it out

When no playbook fits, design one before code, so a reviewer who steps away can audit the plan the work followed. Adapted from pstack's figure-it-out and show-me-your-work ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

A narrower skill wins when one fits: `samstack:architect`, `samstack:swarm`, `samstack:arena`, `samstack:interrogate`.

## Frame

In a few lines, then go on without a go-ahead:

- **Done as a falsifiable predicate** a command or loop can show true or false on the real product (`samstack:testing`).
- **Scope, quantified:** rough units and the blockers grounding turned up.
- **Rigor level, biased high** for one-way doors or wide blast radius. Rigor is gates and artifacts, not trying harder.

## Design the workflow

- Atomic units that each land on their own; riskiest unknown first; the verification harness and a pre-change baseline before the features.
- `samstack:architect` for a one-way-door decision, `samstack:arena` when it's contested.
- Fan out only across seams (`samstack:parallelism`).
- Landing: small flat PRs, at most two stacked; everything produced lands in this work's PRs or is dropped.
- Write the phase list down; it is what the human reviews.

## Run

Each unit: hypothesis, smallest change, measure against the predicate on the real artifact, keep or undo, verify before the next. Check delegated work with something other than the worker. If the gate is wrong, fix it in its own change, never route around it. Verdicts are `VERIFIED`, `NOT VERIFIED` or `INCONCLUSIVE`; inconclusive is not a pass.

## Audit trail

One append-only TSV in a scratch folder out of git, one row per decision, single-line cells: `ts`, `phase`, `decision`, `why`, `evidence`, `result`. Evidence is a pointer that resolves (commit, PR, `file:line`, artifact path). Log forks, finished units with their result, pivots with their trigger, blockers, gate fixes. A wrong call gets a superseding row; the old row stays. Write rows as each step lands. Before handing back, check every row's evidence resolves. Put the trail in the PR when a reviewer needs it.

## Hand back

Check the whole against the predicate on the real product. Reply with verified or not first, then the playbook, rigor level and why, the trail's path, and what is open.
