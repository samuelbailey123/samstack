# Lessons

One line each, dated. Delete a line once a check enforces it.

- **A PR can merge before your last push** (2026-08-29); `MERGED` still reads as success. Check `git show origin/main:<path> | grep` for something only your last commit added; if missing, branch from `origin/main`, cherry-pick, open a follow-up.
- **`gh pr view --json state && git push` is not a guard** (2026-10-05): the read exits 0 on MERGED and the push recreates the branch. Branch on the state's value.
- **CI checks the merge, not the branch** (2026-09-01). `git merge origin/main` before trusting a local green.
- **Two green PRs can break main together** (2026-08-04): a dependency removal plus a new usage, or a new protocol requirement plus a new conformer. Before merging, re-grep the latest `origin/main` (`git grep -n ': ProtocolName' origin/main`).
- **A clean merge can break the build** (2026-08-31). After a merge touching a type both sides edited, run `swift build --build-tests`, not `swift build`. Rename yours, everywhere.
- **Neither side of a conflict can be right** (2026-09-01) when the sides are different symbols that each moved; count each symbol's definitions across the merged tree.
- **A security fix on main can be reopened by your branch** with no conflict (2026-08-10); re-check a pattern main just fixed against your new code.
- **Rerun the red SHA before blaming a commit** (2026-09-01). A diagnostic that only speaks on failure gives nothing on green; say "no number exists".
- **Check githubstatus.com first** when CI misbehaves (2026-08-06); an Actions outage looked like dead runners and prod CI was restarted on a misdiagnosis.
- **A job log grep matches the step's own source echo** (2026-10-19); filter the echo before counting.
- **A Proof redaction lags the secret scanner** (2026-12-15): one printed `curl -u` passwords, key-named settings and npm and Stripe keys that gitleaks flags. Plant one line holding every shape the scanner's rules name, and check none survives.

- **`gh pr merge --delete-branch` on a stack base closes the dependent PR** for good (2026-10-15). Merge without it, `gh pr edit N --base main`, then delete. Never delete a branch a worktree has checked out.
- **Push the rebase before retargeting** a stacked PR (2026-10-18), or a conflict-fixer bot fires on DIRTY: `git push --force-with-lease=<branch>:<fetched sha>`, then retarget.
- **`--force-with-lease` is armed by fetch** (2026-08-29) and overwrites a teammate's push; add `--force-if-includes` (inert once the lease names `<ref>:<sha>`). On a shared branch, prefer not force-pushing.
- **Keep long-running branches rebased on main** (2026-04-24): check `git rev-list --count HEAD..origin/main` before dispatching, rebase, then reinstall deps.

- **Never commit while a subagent may be mid-mutation-test** (2026-08-19); `git status` looks the same. Get "nothing mid-mutation" first.
- **Commit (even WIP) before `reset --hard`, `checkout -- .` or `switch`** (2026-08-10).
- **`git checkout <ref> -- <path>` is a cherry-pick, not an undo** (2026-09-01); diff the result against what you meant to match.
- **Files "modified externally" at once** (2026-08-05): run `git branch --show-current` first; another session may have switched the shared worktree. Don't switch it back.
- **Someone else may update your branch** (2026-08-28); `pull --ff-only` before touching it.
- **Check sibling worktrees before moving shared code** (2026-10-13): `cmp` the file across other agents' worktrees.
- **Read-only agents can clobber worktrees** (2026-06-13). Brief them: "Read files only; no checkout, reset, stash or switch; use `git show <ref>:<path>`."
- **Untracked in a worktree is not on the branch** (2026-08-30), and **an agent's "all fixed" may be uncommitted** (2026-08-13): ask `git show origin/<branch>:<path>`.
- **A worktree on a branch is not evidence it's unmerged** (2026-09-01): `git merge-base --is-ancestor <branch> origin/main`.
- **Two agents wrote the same files** (2026-08-18): diff token streams to split code from comment corruption; re-apply code transforms from the merge base with one writer, drop comment changes, commit at once.
- **Replay against the recorded base SHA**, never `HEAD`, which an orchestrator may have moved (2026-10-07).
- **Shared worktree hazards** (2026-08-04): `git stash`, predictable `/tmp` log names, and a push "rejection" that already succeeded.

- **`gh search prs --state open` includes archived repos** (2026-10-07); add `archived:false`.
- **A freed GitHub name keeps its GCP trust** (2026-10-17). WIF bindings key on `repository_owner_id`/`repository_id`, never names, and every provider has an `attributeCondition`.
- **`ssh-keygen -Y sign … /dev/null` always fails** (2026-08-15); probe signing with a real commit.
- **zsh eats backticks in `git commit -m`** (2026-08-09); write the message to a file with a quoted heredoc and use `-F`.
