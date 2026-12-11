---
name: parallelism
description: When subagents and worktrees earn their cost, and the concurrency caps that bite. Use when planning parallel work or creating a worktree.
---

# Parallelism

## Subagents

- Fan-out subagents write **disjoint files** and leave git to the orchestrator; parallel git in one repo collides on its locks. A helper that owns a whole ask on its own worktree and branch runs its own git through to the merge.
- For an unanchored review, use a specialist agent if you keep one (such as `security-auditor` or `code-reviewer` in `~/.claude/agents/`), else a general subagent.
- Fan-out shapes with their own skills: `samstack:swarm` (coverage over many items), `samstack:arena` (several candidates at one artifact), `samstack:interrogate` (adversaries break a change).

## Worktrees

A worktree is for parallel work that could collide or a risky change; single-file and read-only work skips it.

- Create on its own branch from a named base (`git worktree add <path> -b <branch> <base>`); remove by name once merged.
- A dependent chain is **one agent, one worktree**, at most two stacked PRs (`samstack:git`).
- Caps: one owner-set cap on live sessions, leads and helpers included (the author runs at most 30), and at most 3 pre-PR builds at once on one machine. At the cap, new work waits and idle sessions close first, each keeping its branch and a note. On `index.lock` errors, retry with short backoff.
- **Remove by identity, not history:** only when `git worktree list` shows it on your branch and its commits are on the remote. Leave other agents' worktrees alone whatever their state.
- **A new worktree gets no ignored files.** Copy in `.env` and friends yourself.
- A worktree of `~/.claude` goes **outside** `~/.claude`.

Disk cost and reclamation: `samstack:stability`.

## Budget

After 2–3 failed attempts at the same thing, write down the premise they share and prove it directly with a loop or probe, then change approach.

For a sweep, migration or run of similar edits:

- **Build the lever.** Beyond a couple of edits, write the smallest script or codemod that does or proves the job. Do the first unit by hand, then prove the tool by rerunning it on that unit; keep it safe to rerun. When you fan out, put the recipe, verification contract and fences in one file the helpers read and cannot edit. The tool goes in the diff for the reviewer to rerun.
- **Sequence verifiable units:** known-good state, one change, the check, then the next. Order commits so each proves the work: red loop before the fix, subtraction before reshape, baseline before treatment.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
