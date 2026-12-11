---
name: statechart
description: "Model-check a TLA+ model of a stateful flow and draw it as a Mermaid statechart with the shortest path to each broken rule. Use for 'draw the states', 'model-check this', or a repeat ordering bug."
---

# Statechart

The chart shows how a system moves between states in the reader's words; the reader decides whether the behaviour is right. Adapted from pstack's statechart ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

For flows where events can arrive in a bad order (retries, timeouts, races, cancellation, multi-actor protocols) that have shipped the same class of bug twice. Code with no state to order gets a verification loop instead.

## Run

In a scratch folder outside the repo, write a TLA+ spec and config, then:

```sh
<skill dir>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

Needs Node 22.18–22.x or ≥23.6, Bun ≥1.1.5 or Deno ≥2 (on Windows: `node --disable-warning=ExperimentalWarning <skill dir>/scripts/statechart.ts`), plus TLC and Java: `mise` installs both on first run, or set `TLA2TOOLS` and `JAVA` (11+). If neither is available, say what's missing and stop; don't install a runtime.

## Write the spec

- Each rule the reader agrees to is an INVARIANT, as they stated it; add a variable if the model lacks one. A weakened rule proves nothing.
- Write `Next` as a disjunction of named actions, or TLC names every step `Next`.
- A correct end state still breaks `NoDeadlock` (`CHECK_DEADLOCK` if that name is taken): add a stuttering action true only in end states, e.g. `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`, and label it in `step()`.
- Keep constants small or add a CONSTRAINT: TLC continues past broken states, so an unbounded model can run forever.

## The view (`--view`)

- `state(vars)` returns a string (flat), an array (nested parents) or an object (one parallel region per key). Label states with what the reader sees ("Paying", "Lease held, write pending"), never variable names. A TLA+ sequence arrives as an object keyed from 1; a set as an array.
- `step(action, from, to)` returns the arrow label as the user sees it happen ("you press play", "the connect fails"); same label means one shared arrow. A condition goes in brackets in the reader's words (`[while the file loads]`), except conditions on another region in a regions chart, which the tool writes. Return `null` to hide a step.
- Optional: `group(vars)` names a phase for colouring, `colors` maps groups to classes, `title`.
- Functions are called once per state or step and depend only on their arguments.

Aim for ~20 arrows: coarsen `state()` first, then hide steps. Never merge states that break different rules or drop a state on a bug path. When hiding: keep every state reachable and every state with a model exit showing one, hide all of an arrow's steps or none, and say in the hand-off what's hidden.

## Read and show

States marked `breaks` break a rule in every model state behind them; `mayBreak` in some. The Legend names the rules; say which state breaks which. The report lists "Rules not checked" when a run hit its 100,000-state bound or errored. `tlc.out` is TLC on the config as written; `tlc-RULE.out` is the run that found RULE.

Show `chart.mmd` as a `mermaid` block. Above 500 states only bug paths are drawn; with no bugs, no chart is written. For an image, follow [references/render.md](references/render.md) (Pele), unless the user names another renderer.

## Hand off

Each chart and its Mermaid text, then one line per bug: the rule, the reader's sentence, and the numbered path. Say what the model leaves out and give the command to regenerate with a new `--out`.

When the model describes code, replay each bug path against the real code on made-up data. If it doesn't reproduce, suspect the model. A real bug is fixed in the work that found it, with the repro as its red-then-green loop (`samstack:testing`).
