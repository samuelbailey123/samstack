# Lessons

One line each. Delete a line once a check enforces it.

- **A run can report success having run nothing.** `swift test --filter` exits 0 on no match, `tsc --noEmit` on a references-only root checks nothing (use `tsc -b`), and a Turbo-cached pass hides a suite that never ran. Demand a count.
- **Green Vitest can exit non-zero** on an unhandled error after teardown; look for "Errors N errors".
- **Vitest globs find agent worktrees**: `exclude: [...configDefaults.exclude, '**/.claude/**']`.
- **`set -e` is unreliable in a Bash-tool chain**; a chain printing `lint: 2077 errors` still pushed. Gate each step, or run `bash -e script.sh`.
- **`cmd | grep -q X` in an `if` under pipefail is false on a match** (SIGPIPE 141). Capture to a variable and `case` on it.
- **`[ "$x" -lt "$floor" ]` fails open on a non-number.** Write `if ! [ "$x" -ge "$floor" ] 2>/dev/null; then refuse; fi`.
- **Scanning guards pass on an empty scan.** Pin one case from live source that has to report.
- **An absence check fails open.** Pair it with a positive control proving the window was long enough, and treat missing tool output as truncation until a query by name says otherwise.
- **Verify red per case**, not per list: a case added after the red run was never shown to fail.
- **Use the real exported predicate and production's input**, and evaluate a gate under the config that ships.
- **Pin the property, not a design-owned value**, or two green PRs make a red main.
- **A fixture that fails the component's schema tests only the error branch.**
- **Mutate in a detached worktree**, restore from a `cp` taken before the first mutant, and report applied, built and caught as three numbers; one that didn't compile looks caught.
- **A longer timeout only makes a flake rarer.** One step burning the deadline while its neighbours take 30 ms means the value never arrives.
- **A killed `swift test` orphans a driver holding `.build`**: PPID 1 at 0% CPU, kill it by PID.
- **Pixel counts break across macOS point releases**; compare `differenceBounds(from:)` with a point tolerance.
- **SwiftUI views need a real window**: `ImageRenderer` draws nothing in `ScrollView` or `List`. Show it in an `NSWindow` and `screencapture -l`.
- **SwiftUI hit-tests the drawn shape**; add `.contentShape(Rectangle())`.
- **`spawnSync` starves an in-process test server**; use async `spawn`.
- **Playwright `page.clock` fakes `requestAnimationFrame`**; use `waitForFunction(fn, arg, { polling: 'raf' })`.
- **Early Playwright screenshots fake hydration-mismatch errors** via `caret: hide`; pass `{ caret: "initial" }`.
- **`textContent` and built HTML include the RSC payload**, double-counting; use `innerText`.
- **Home-screen PWA**: emulate the notch with CDP `Emulation.setSafeAreaInsetsOverride` (top 59, bottom 34); sweep for inputs under 16px.
