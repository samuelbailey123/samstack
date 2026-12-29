# Lessons

One line each. Delete a line once a check enforces it.

- **`gh pr view --json state && git push` is not a guard**: the read exits 0 on MERGED and the push recreates the branch. Branch on the state's value.
- **CI checks the merge, not the branch.** `git merge origin/main` before trusting a local green.
- **Two green PRs can break main together**, and so can a clean merge. Re-grep the latest `origin/main` for the symbol you removed or required, and build the tests too (`swift build --build-tests`).
- **A security fix on main can be reopened by your branch** with no conflict; re-check a pattern main just fixed against your new code.
- **Check githubstatus.com first** when CI misbehaves; an Actions outage looked like dead runners and prod CI was restarted on a misdiagnosis.
- **`--force-with-lease` is armed by fetch** and overwrites a teammate's push; `--force-if-includes` is inert once the lease names `<ref>:<sha>`.
- **Push the rebase before retargeting** a stacked PR, or a conflict-fixer bot fires on DIRTY.
- **Commit (even WIP) before `reset --hard`, `checkout -- .` or `switch`**, and never while a helper may be mid-mutation-test.
- **Files "modified externally" at once**: run `git branch --show-current` first; another session may have switched the shared worktree. Don't switch it back.
- **`git stash` is shared by every worktree**; make a WIP commit instead.
- **An agent's "all fixed" may be uncommitted**, and its report is a lead, not a finding: read `git show origin/<branch>:<path>` before passing it on.
- **A quiet agent may still be editing.** Resume the same agent after a usage limit; a replacement gets a fresh worktree and branch.
- **`isolation: "worktree"` branches from the default branch**, not the lead's. Briefs start with `git switch -c <name> <exact SHA>`.
- **A worktree on a branch is not evidence it's unmerged**, and a dead session strands commits no PR lists: `git merge-base --is-ancestor <tip> origin/main`.
- **`gh search prs --state open` includes archived repos**; add `archived:false`.
- **A freed GitHub name keeps its GCP trust.** Bind on `repository_owner_id` and `repository_id`, never names.
- **`ssh-keygen -Y sign … /dev/null` always fails**; probe signing with a real commit.
- **zsh eats backticks in `git commit -m`**; write the message to a file and use `-F`.
