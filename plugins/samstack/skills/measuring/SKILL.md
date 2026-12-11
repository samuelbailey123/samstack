---
name: measuring
description: "Vet a measured number (speedup, regression, latency, eval) before reporting or acting on it. Use when you run a benchmark, report a number, or choose between options on one."
---

# Measuring

Before reporting or acting on a number, rule out that it measured something else: errors, skipped or cached work, code that never ran, an untuned side, noise, or a piece too small to matter. Answer each question from a run, not from reading code.

A ballpark the user asked for needs one run plus questions 4 and 7, and says it is one run. A choice between options gets the full check.

## Before you run

- Write the claim in the words you'd ship it ("export is 30% faster at p50 on the 60k-row dataset"), the result that would change your decision, and the noise floor.
- Read the measurement script: what it times, counts and ignores.
- Check `uptime` and the core count. If the machine is busy and you can't stop the load, interleave the sides and say so.

## The questions

1. **Why not double?** Name the limiter with a profiler in a run you don't report. Watch the load generator too. When a change didn't move the number, the limiter says why.
2. **Was it tuned?** Every side runs as production does: release builds, prod flags, pools, batching, caches as warm as prod. A limiter that is a setting (a commit per row, a debug build, a missing index) means that side is untuned: tune it and re-measure, or pick no winner.
3. **Did it break limits?** Compare against disk and network bandwidth and core count. Removing a piece that takes 10% of the run gives at most ~11%. A result past a limit measured a cache, a no-op or a bug.
4. **Did it error?** Count failures and check outputs are correct; rejections are fast, timeouts slow.
5. **Does it reproduce?** At least 5 runs per side, alternating A, B, A, B. Report median and range; a gap inside the run-to-run spread is no difference.
6. **Does it matter?** Measure the end-to-end path a user waits on and report the micro result as a share of it.
7. **Did it even happen?** Confirm the work ran inside the timed region: un-iterated generators, un-awaited promises and JIT-discarded results produce numbers for nothing.

For an eval: did every run do the task, does the gap hold across trials and models, does the scenario matter.

## Report

- Lead with faster, slower, no measurable difference, or inconclusive.
- Number, unit, run count, range, limiter: "p50 41 ms to 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core."
- Inconclusive when you can't name the limiter, a side ran untuned, or 4 and 7 went unchecked; name the gap.
- A PR body carries one primary number; runs and evidence go in a linked artifact.

Adapted from pstack's benchmark-checklist and explain-the-number skills ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.
