---
name: arena
description: "Several candidates attempt one task; pick a base and graft the best of the rest. Use for 'arena this', 'try it a few ways', or an artifact you can't rank without seeing options built."
---

# Arena

N candidates attempt the same task; you build on the strongest and graft in what the others did better. Adapted from pstack's arena ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`. Skip it when the shape is settled or the work is mechanical; use `samstack:architect` for a design you can rank by thinking.

## Frame

1. State the artifact. Every candidate gets the same prompt.
2. Write a 3–6 criterion rubric for the picker and judge only; candidates see only the task.
3. Three candidates by default, two minimum. Count them and the judge against the owner's session cap; near it, cut candidates, not the judge. Vary `model` across candidates when more than one is offered; with one model, give each a different design direction.
4. Each candidate gets its own output: `isolation: "worktree"` for code, a scratch folder otherwise. Candidates never push, open PRs or file tickets.

## Fan out and judge

Launch all N in one message, each brief self-contained, asking for the artifact plus a short rationale naming the alternatives it rejected. Go on with N-1 if one produces nothing.

When stakes justify it, run one read-only `Explore` judge on a different model, scoring candidates by path label against the rubric and recommending a base. Say so if you skip it.

## Pick and graft

Read every candidate end to end and score criterion by criterion; compare with the judge, and if you disagree read both rationales. Pick the base a maintainer can extend most easily; on a tie, the cleaner boundary or smaller API. Port one or two things from each loser by hand. If candidates converge, ship the consensus; if they diverge wildly, reframe and re-run once.

## Verify and land

Prove the synthesized artifact with a loop (`samstack:testing`). Remove every candidate worktree and folder by name. The artifact lands in the one piece of work's PRs or is dropped; no candidate branch outlives the run.

The PR or ticket gets a synthesis note: base and why, the judge's verdict or that it was skipped, each graft and its source, rejections, dropouts, verification. The reply to the user says which shape won and where it is, and stops.
