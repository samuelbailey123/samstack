---
name: git
description: Git worktrees, PR state, matching a reviewed commit and checking merge ancestry.
---

# Git and pull requests

The project's `CONTRIBUTING.md`, hooks and branch protections define its checks and merge policy.

- `gh pr view --json state,headRefOid,baseRefName` exposes the head and base. A closed or merged PR can still return success. New pushes to that branch do not change the merge.
- The merge option `--match-head-commit <sha>` refuses a different head. The base can still advance independently.
- `git merge-base --is-ancestor <sha> origin/main` checks ancestry in the last fetched history. A squash or rebase can change commit IDs even when the content made it in.
- Deleting the base branch of a dependent PR can close it. The target of a stacked PR is visible in `baseRefName`.
- `git worktree list --porcelain` maps paths to branches and commits. Worktrees share refs and stashes. Each checkout has its own index and ignored files.
- Published proof artifacts have the PR's audience. Raw build logs can contain credentials, machine names and private paths.

[Git and CI notes](lessons.md)
