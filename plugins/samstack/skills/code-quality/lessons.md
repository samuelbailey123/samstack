# Lessons

One line each. Delete a line once a check enforces it.

- **zsh doesn't word-split `$VAR`**: a flag string passes as one argument and `for f in $FILES` runs once. Use a real array.
- **zsh arrays are 1-indexed**, `${branch}` needs its braces before a `:`, and `status`, `path`, `argv` and `pipestatus` can't be your own variables.
- **`pgrep -f` matches the waiting shell**; use `pgrep -x` in wait conditions.
- **A waiter must die with its start**: `|| { echo why; exit 1; }` on each step, a printed deadline, and a unique done-marker per run.
- **An env var in `(( ))` is code**: bash evaluates `a[$(cmd)]`. Validate every numeric knob.
- **`git grep -E` has no `\b` or `\s`**; use `-w` or `-P`, and search for a known-present token before concluding "unused".
- **`jq fromdateiso8601` aborts on fractional seconds** mid-stream, leaving a partial sweep.
- **Grep for the raw operation, not the helper's name** (`JSON.parse`, `toFixed(1)`, a raw-SQL table name): a caller with its own inlined copy is what you missed.
- **A header fix wired into one hop of several** isn't a fix; enumerate every internal hop and read it from one definition.
- **Forward the truth, never re-derive it.** Build fixtures through the real types and state machine.
- **ncu skips prerelease pins and the overrides block.** Diff audits before and after.
- **Stale Swift objects fake a link error** after a branch switch; `rm -rf .build`.
- **The ASC API key can't cloud-sign.** Export with `-allowProvisioningUpdates` and no `-authentication*` flags, using Xcode's signed-in Apple ID.
- **A closed fd lives on in a concurrent `posix_spawn` child** until exec; never assert "gone" right after close.
- **Writing to a dead child's stdin raises SIGPIPE** and kills the app; set `F_SETNOSIGPIPE` on the write end.
- **`contentsOfDirectory(at:)` resolves `/var` to `/private/var`**; compare against the caller's path.
- **A row moving between `ForEach` blocks in a `LazyVStack` renders stale**; use one `ForEach` over an enum of rows.
- **`.fixedSize(horizontal: false, vertical: true)` text in a flexible pane** lifts the whole window; use `.lineLimit(n)`.
- **`Text("#\(number)")` groups digits** ("#2,408"); use `Text(verbatim:)` for identifiers.
- **`ViewThatFits` tests the unwrapped ideal width**; set `.frame(idealWidth:maxWidth:)`.
- **A hidden tab omits intersection-lazy content.** Assert `document.visibilityState === "visible"` first.
