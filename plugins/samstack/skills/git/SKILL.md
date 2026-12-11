---
name: git
description: Branch, commit, PR and push discipline. Use when committing, pushing, opening a PR, or creating a repo.
---

# Git

## Pushing

Nothing is pushed to `main` or `master`; it goes through a PR. Any other branch needs nobody's go-ahead: push it, open the PR, and report it done. Amend or re-sign with `--force-with-lease --force-if-includes` as flags on the command, leaving git config alone. A bare `--force` asks first.

Before pushing to a branch that already has a PR, read the PR's state (`ship_status` where Houston is connected, else `gh pr view`). If it is merged or closed, branch fresh from the default branch and cherry-pick; pushing there silently orphans the work.

## Commits

- One commit per coherent change, not per file; unless the repo squash-merges, they land in `main` as they are.
- Signed, so they show Verified. Let the signing agent prompt; leave its socket and git config alone.
- **One committer: the user.** No co-author trailers and no tool attribution, in the message or anywhere else.

## Pull requests

Fill the description from the commits, link the ticket, name the evidence (`samstack:testing`). PR CI gates nothing; the pre-PR hook is the gate. Merge with:

```bash
gh pr merge --merge --admin --match-head-commit <head sha>
```

`--match-head-commit` refuses if anything was pushed after the hook ran. Don't wait on PR CI. After the merge, read the merged content on `origin/main` ([lessons.md](lessons.md), "A PR can merge before your last push") and watch `main`'s run; a red `main` gets a forward fix PR.

## Repositories

Creating a repo, or running `git init`, needs the user to say so first. New repos are **private** unless the user says otherwise. A throwaway repo a verification loop makes and deletes in its scratch home needs no go-ahead. Add `.claude/` and other agent-scratch dirs to `.gitignore` on first commit.

## Dependent chains

When change B builds on unmerged change A, stack at most two PRs, base the upper PR on the lower branch, and keep the whole stack in one worktree with one agent: `git rebase --update-refs` silently skips a branch checked out in another worktree. Merge bottom-up; retarget the upper PR before deleting the merged branch, or GitHub closes it. Independent changes stay one flat PR each.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
