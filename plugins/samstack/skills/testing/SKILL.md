---
name: testing
description: Selecting regression checks, isolating product tests and interpreting performance measurements.
---

# Testing

The repository's `CONTRIBUTING.md` and check scripts define the required checks. The [starter kit](../../kit/README.md) contains reusable examples.

A known failure or deliberate break can show whether a check detects the intended regression. An empty test selection can exit successfully. The executed case count distinguishes a pass from an empty run.

| Behavior | Useful evidence |
|---|---|
| Source or dependency constraint | A lint that identifies the offending construct |
| Logic reachable with a direct call | The same input fails before a fix and passes after it |
| Application wiring, packaging or persistence | A [product verification loop](references/loops-by-kind.md) on the built artifact |

## Isolation

A scratch home with separate storage, configuration, ports and app identity isolates a run. Production endpoints and credentials make a test unsafe. Data created through the product's write path exercises serialization. A second view, such as a read after relaunch, can detect a UI success that never reached storage. Recorded PIDs and paths identify resources owned by a run.

## Performance

Queue time, build time and test time contribute separately to the wait. Counts of files read or operations avoided measure work. Elapsed time needs comparable builds, inputs, load and cache state. Alternating repeated runs exposes drift. The median and range show how large a difference is compared with ordinary variation.

[Testing notes](lessons.md)
