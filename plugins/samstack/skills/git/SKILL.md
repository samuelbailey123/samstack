---
name: git
description: Branch, commit, PR, push and worktree discipline. Use when committing, pushing, opening or merging a PR, or creating a repo or worktree.
---

# Git

## Pushing

Work reaches `main` through a PR. Any other branch needs nobody's go-ahead: push it, open the PR, and report it done. Amend or re-sign with `--force-with-lease --force-if-includes` as flags on the command, leaving git config alone. A bare `--force` asks first.

Before pushing to a branch that already has a PR, read the PR's state. If it is merged or closed, branch fresh from the default branch and cherry-pick; pushing there silently orphans the work.

## Commits

- One commit per coherent change, not per file; unless the repo squash-merges, they land in `main` as they are.
- Signed, so they show Verified. If the configured signer fails, diagnose its error without changing the socket or Git configuration.
- **One committer: the user.** No co-author trailers and no tool attribution, in the message or anywhere else.

## Pull requests

The body names the evidence (`samstack:testing`) and links the ticket if there is one.

The pre-PR hook is the merge gate. Don't wait on PR CI, unless the repo has no hook, or its CONTRIBUTING or the procedure you are following asks for green CI. Merge the head that passed, so anything pushed since is refused:

```bash
gh pr merge --merge --admin --match-head-commit <head sha>
```

After the merge, read the merged content on `origin/main`: a PR can merge before your last push.

Where the repo publishes the hook's pass, it goes on the PR as its `Proof` artifact:

```bash
gh pr-artifact publish <pr> -R <owner>/<repo> --name Proof --commit <head sha> --body-file proof.md
```

Where a hook refuses gh extensions, `gh api -X PUT repos/<owner>/<repo>/pulls/<pr>/artifacts/Proof --input -` takes `{"type": "generic", "body": …, "commit_oid": …}`. Anyone who can read the PR reads the artifact, so strip secrets, home paths and machine names, then run the repo's secret scanner over it. A hit means the redaction missed a shape: fix the redaction, not the log.

## Repositories

Creating a repo, or running `git init`, needs the user to say so first, except for the throwaway repo a verification loop makes and deletes in its scratch home. New repos are **private** unless the user says otherwise. Add `.claude/` and other agent-scratch dirs to `.gitignore` on first commit.

## Worktrees

For parallel work that could collide, or a risky change; single-file and read-only work skips it.

- **It gets no ignored files.** Copy `.env` and friends in, or list them in `.worktreeinclude` for one Claude Code makes.
- **Remove by identity, not history:** only when `git worktree list` shows it on your branch and its commits are on the remote. Leave other agents' worktrees alone whatever their state.
- A worktree of `~/.claude` goes **outside** `~/.claude`.

## Dependent chains

When change B builds on unmerged change A, stack at most two PRs in one worktree with one agent. Merge bottom-up, and retarget the upper PR before deleting the merged branch, or GitHub closes it for good.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
