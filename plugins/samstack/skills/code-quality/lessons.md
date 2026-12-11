# Lessons

One line each, dated. Delete a line once a check enforces it.

- **zsh doesn't word-split `$VAR`** (2026-07-27): a flag string passes as one argument and `for f in $FILES` runs once. Run CI-bound scripts under `bash -c`, use real arrays, or `${=VAR}` in zsh.
- **zsh arrays are 1-indexed** (2026-08-10), so `${arr[0]}` is empty and array-driven background pollers silently no-op. Use POSIX string ops or `set --`. Never assign `status`, `path`, `argv` or `pipestatus`.
- **zsh `:` modifiers and builtins** (2026-10-22): write `${branch}` before any `:`, call `/usr/bin/log`, never `pkill -f` a pattern in your own command line.
- **A pipe swallows the exit code** (2026-09-01). Capture `out=$(cmd); rc=$?` first. Count suites, not failures: a killed run prints `0 failures` for what it reached.
- **`pgrep -f` matches the waiting shell** (2026-08-30); use `pgrep -x` in wait conditions.
- **A waiter must die with its start** (2026-10-22): `|| { echo why; exit 1; }` on each step, a printed deadline, and a unique done-marker per run.
- **Cleanup belongs in a trap** set before starting anything: `trap 'kill "${PIDS[@]}" 2>/dev/null' EXIT INT TERM` with exact PIDs (2026-09-01). `pkill` by name has killed other agents' runs.
- **`/bin/sh` prints "Terminated: 15" to stderr** when reaping a killed job (2026-10-12): `exec 3>&2 2>/dev/null`, then `"$@" 2>&3 3>&- &`.
- **An env var in `(( ))` is code** (2026-08-01): bash evaluates `a[$(cmd)]`. Validate every numeric knob.
- **BSD `tr` slugs depend on locale** (2026-08-07); pin `LC_ALL=C`.
- **`git grep -E` has no `\b` or `\s`** (2026-10-05); use `-w`, `-P` or `[[:space:]]`, and run a control search on a known-present token before concluding "unused".
- **`jq fromdateiso8601` aborts on fractional seconds** (2026-08-09) mid-stream, leaving a partial sweep.
- **`ps` ELAPSED is age, not load** (2026-10-12); divide TIME by ELAPSED or sample %CPU repeatedly, and report one reading as "at HH:MM".

- **Grep what the code uses** (2026-08-15): Prisma's camelCase accessor misses raw-SQL table names; mapped columns miss literal names.
- **A helper fix that changes nothing** (2026-08-05): a caller inlined its own copy. Grep for the raw operation (`JSON.parse`, `fetch(`), not the helper's name.
- **A header fix wired into one hop of several** (2026-08-19). Enumerate every internal hop before calling it fixed, and read it from one definition.
- **A shared display rule looks adopted when you grep its helper** (2026-08-22). Grep the render (`toFixed(1)`, `%.1f`), subtract the importers, investigate the difference.
- **Partial styles migration manufactures drift** (2026-08-01). `grep -n "^export" <styles-file>` and account for every line; look at the deployed page after.
- **Validate tickets before building** (2026-07-25). `git fetch` and read the symbol on `origin/main`; a stale local main nearly re-fixed fixed code.
- **Forward the truth, never re-derive it** (2026-08). A view or fixture showing an untrue value loses its ability to compute it; build fixtures through the real types and state machine.
- **Reproduce in the real environment** (2026-07-25): the runtime through a login shell (`zsh -lc`, `which -a`), names that can't be cached yet, per-call timings.
- **A rebuild looks like a stall** (2026-08-30). Find the phase from the work's own output, and match the pid explicitly.
- **Record machine, configuration and process count beside every number** (2026-09-01); one idle process is not the platform.

- **A fresh asdf Node has no yarn** (2026-10-07): `ASDF_NODEJS_VERSION=<v> corepack enable && asdf reshim nodejs <v>`, then `yarn --version`.
- **ncu skips prerelease pins and the overrides block** (2026-08-05). Diff audits before and after; raise each override floor to the advisory's `patched_versions`.
- **Node resolves `node_modules` from the script's folder** (2026-06-12); keep a loop's runner inside the worktree it drives.
- **Stale Swift objects fake a link error** after a branch switch (2026-08-30); `rm -rf .build`, or measure in a fresh worktree.
- **The ASC API key can't cloud-sign** (2026-10-16). Export with `-allowProvisioningUpdates` and no `-authentication*` flags, using Xcode's signed-in Apple ID. Don't create or revoke distribution certificates.
- **A closed fd lives on in a concurrent `posix_spawn`** child until exec (2026-10-12); never assert "gone" right after close; bind without `listen`, or poll with a deadline.
- **Writing to a dead child's stdin raises SIGPIPE** and kills the app (2026-10-12); set `F_SETNOSIGPIPE` on the write end.
- **Pillow `getbbox()` on RGBA reads alpha only** (2026-10-12); `.convert("RGB")` before `ImageChops.difference`, and count changed pixels.
- **"When did this arrive" is Date Added** (`addedToDirectoryDateKey`), not mtime (2026-10-12).
- **`contentsOfDirectory(at:)` resolves `/var` to `/private/var`** (2026-10-21); compare against the caller's path.

- **A row moving between `ForEach` blocks in a `LazyVStack` renders stale** (2026-10-13); use one `ForEach` over an enum of rows.
- **`.fixedSize(horizontal: false, vertical: true)` text in a flexible pane** lifts the whole window (2026-10-13); use `.lineLimit(n)`.
- **`Text("#\(number)")` groups digits** ("#2,408") (2026-10-12); use `Text(verbatim:)` for identifiers.
- **`ViewThatFits` tests the unwrapped ideal width** (2026-10-10); set `.frame(idealWidth:maxWidth:)`.
- **A filled button has two contrast axes**, label-on-fill and fill-on-surface (2026-08-01): four figures across both themes, translucent fills composited over their real backdrop.
- **Hit-area expansion** (2026-08-15): equal-and-opposite longhands (`paddingTop`/`marginTop`), proven by tapping just inside each edge with viewport coordinates from `getBoundingClientRect`.
- **A hidden tab omits intersection-lazy content** (2026-08-20). Assert `document.visibilityState === "visible"` and a firing `requestAnimationFrame`; confirm a resize via `innerWidth`.
