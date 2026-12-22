# Lessons

One line each, dated. Delete a line once a check enforces it.

- **A wrapper can report success having run nothing** (2026-09-01): "exit 0" on a 148-byte log with zero tests. Demand a count (`Executed [1-9]`, a suite roll-call) and check log size and mtime.
- **`swift test --filter` exits 0 on no match** (2026-09-01); treat `Executed 0 tests` as failure.
- **`tsc --noEmit -p tsconfig.json` on a references-only root checks nothing** (2026-10-17); use `tsc -b` or each project's config.
- **A Turbo-cached pass can hide a suite that never ran** (2026-07-28); re-run the file directly on clean main (`npx vitest run <file> --root apps/<app>`).
- **Vitest globs find agent worktrees** under `.claude/worktrees` (2026-09-09): `exclude: [...configDefaults.exclude, '**/.claude/**']`.
- **Green Vitest can exit non-zero** on an unhandled error after teardown (2026-08-10); look for "Errors N errors". Empty `gh run view --log`: read `jobs/<id>/logs` via the API.
- **`set -e` is unreliable in a Bash-tool chain** (2026-09-10): a chain printing `lint: 2077 errors` still pushed. Gate each step with `[ "$errs" = 0 ] || { echo FAIL; exit 1; }` or run `bash -e script.sh`.
- **`cmd | grep -q X` in an `if` under pipefail skips on a match** (2026-10-10): SIGPIPE 141 makes it false, and it let an ungated PR merge. Capture to a variable and `case` on it.
- **`[ "$x" -lt "$floor" ]` fails open on a non-number** (2026-10-05). Write `if ! [ "$x" -ge "$floor" ] 2>/dev/null; then refuse; fi` and test it with a non-numeric input.
- **Scanning guards pass on an empty scan** (2026-08-16). Pin one case from live source that must report; mutate the scanner (stub the resolver to `[]`), not the check.
- **An existence guard proves nothing about use** (2026-08-21); assert a non-zero count on the far side of a mapping.
- **Self-comparison pins nothing** (2026-08-28); only a recorded golden does.
- **Test carve-outs hide bugs** (2026-11-13); prove each excused case separately, and list what a fuzz generator can't produce.
- **Negative assertions fail open** (2026-07-26, 2026-08-30). Assert something only a working system produces; an absence check on async work needs a positive control proving the window was long enough.
- **Never raise an alarm from absence** in tool output (2026-09-01); truncation looks like deletion. Paginate or query by name.
- **Read the output you filtered**, not the pattern you filtered with (2026-08-30).

- **Verify red per case**, not per list: a case appended after the red run was never shown to fail (2026-08-30).
- **A pin must use the real exported predicate and production's input** (2026-08-15); then delete the guarded code and watch it go red.
- **A guard against an impossible state needs a seed that builds that state** (2026-08-30); delete the guard and watch red.
- **An idempotence guard is proven by the side effect the second call must not have** (2026-09-01).
- **A differential render check passes on any difference** (2026-08-30); enumerate what moves between A and B, or extract the value as a pure function and assert it.
- **A gate evaluated under a config that doesn't ship passes everything** (2026-09-01); a gate that never rejects is the tell.
- **A tolerance can't see a smaller defect** (2026-08-30); assert discrete consequences exactly.
- **A total can't see which member moved** (2026-09-01); check named members.
- **Pin the property, not a design-owned value** (2026-08-15); derive the case from what the guard reads, or two green PRs make a red main.
- **Check against the canonical expression, not the literal** (2026-09-01).
- **Tokenising a value blinds a numeric guard** (2026-08-15); resolve the token in the guard.
- **A new gating field flips fixtures to the withheld state** (2026-08-23); set it in every fixture rather than re-recording snapshots.
- **A fixture that fails the component's schema tests only the error branch** (2026-08-16); assert formatted output, build fixtures from the schema's field names.
- **A control needs the material that fails** (2026-08-31); simple data passed 6/6 while the suite failed 7/8.
- **Prove the apparatus on identical input** before blaming code (2026-09-01). When numbers don't reproduce, first diff how the harness builds the thing against the shipping entry point. Report rates ("7 of 8 in release").
- **A caught mutant can still be worthless** (2026-09-01); would a user notice it?

- **Mutate in a throwaway detached worktree** (2026-08-30): `git worktree add --detach <scratch> HEAD`.
- **Restore from a `cp` taken before the first mutant**, never `git checkout --` (2026-08-31); put restore in the script and end on a green run.
- **Report applied, built and caught as three numbers** (2026-08-31); a mutant that didn't compile looks caught.

- **A silent timeout blames the wrong code** (2026-08-30); make the timeout fail the step. A longer timeout only makes the flake rarer.
- **A snapshot can't assert order** (2026-08-31); record every value with its time and assert the list.
- **One step burning the deadline while neighbours take 30 ms** (2026-09-01) means the value never arrives, not contention.
- **A lower bound can be paid by unrelated latency** (2026-08-31); warm up before the window and mutation-check the bound.
- **A probe must run where the bug lives** (2026-09-01). To settle an ordering race, call the two paths in the losing order directly.
- **Compare against a baseline log**, not the spec (2026-08-07).
- **Probe prod read-only before diagnosing scale** (2026-08-04), from where the app's environment lives; never copy prod credentials to a laptop.

- **A killed `swift test` orphans a driver holding `.build`** (2026-09-01); PPID 1 at 0% CPU, kill it by PID.
- **macOS Go fork-heavy suites leave stragglers** (2026-09-18): `ps aux | grep '[p]kg.test'`, kill by PID; a wedged one needs a reboot.
- **Huge Swift Testing arguments truncate GitHub logs** (2026-10-15); give large cases a short `testDescription`.
- **Pixel counts break across macOS point releases** (2026-09-01); compare `differenceBounds(from:)` with a point tolerance. Rendered-frame diffs test geometry, never colour.
- **SwiftUI hit-tests the drawn shape** (2026-08-30); add `.contentShape(Rectangle())`. Measure with a synthesised click in an `NSHostingView` at coordinates from the standard (44), not the constant under test.
- **SwiftUI views need a real window** (2026-10-12): `ImageRenderer` draws nothing in `ScrollView`/`List`. Show it in an `NSWindow` and `screencapture -l`.
- **A screenshot hook's push during an opening sheet is lost** (2026-10-22); wait ~800 ms.
- **`spawnSync` starves an in-process test server** (2026-10-06); use async `spawn`.
- **Vitest 5 under Yarn needs an explicit `vite`** (2026-10-07): `yarn add -D 'vite@^<patched 8.x>'` before `yarn up vitest`.
- **Playwright `page.clock` fakes `requestAnimationFrame`** (2026-10-12); use `waitForFunction(fn, arg, { polling: 'raf' })`.
- **Playwright `click()` timing includes a Server Action redirect** (2026-10-06); time in-page with `performance.now()` and a MutationObserver.
- **Early Playwright screenshots fake hydration-mismatch errors** (2026-06-10) via `caret: hide`; screenshot after hydration, or `{ caret: "initial" }`.
- **`textContent` and built HTML include the RSC payload** (2026-08-31), double-counting; count tags, use `innerText`.
- **Home-screen PWA** (2026-10-17): use `apple-mobile-web-app-status-bar-style: black`; emulate the notch with CDP `Emulation.setSafeAreaInsetsOverride` (top 59, bottom 34); sweep for inputs under 16px and `scrollWidth > clientWidth`.
- **Design-handoff px values were computed, ~4px low** (2026-08-15); render and measure.
- **Claude in Chrome** (2026-09-10, 2026-10-22). Clicks dispatch nothing until a screenshot activates the tab after `navigate`. `javascript_tool` returns ~1,000 chars and blanks hex hashes; `get_page_text` returns 25 KB+.
