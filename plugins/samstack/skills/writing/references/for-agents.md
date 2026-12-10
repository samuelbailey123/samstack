# Writing for agents

Reached from [`SKILL.md`](../SKILL.md) for a document an agent reads: a skill, a `CLAUDE.md` or `AGENTS.md`, a prompt, or a doc behind a pointer. For a skill's frontmatter and how it gets invoked, also read [SKILL-MECHANICS.md](SKILL-MECHANICS.md).

## Two loads

**Context load** is what always-loaded text costs on each turn: an `AGENTS.md` line, a skill description. **Cognitive load** is what the human pays to remember which documents exist and when to reach for them. Each document or pointer you add spends one.

## Pointers

A skill description, or a line naming a doc, is a pointer: its wording, not its target, decides whether the agent reads the target. Say what the material is and give one trigger per distinct case, leading with the word that should fire it. When an agent misses material it needed, sharpen the pointer before inlining the material.

## What goes where

- Inline what each run needs. Move what only some runs need into its own file behind a pointer.
- Keep a concept's definition, rules and caveats under one heading, and each meaning in one place.
- Leave out what the agent finds with one command (`package.json` scripts, the layout, `--help`), because the copy goes stale. Write down the unwritten convention, the reason for a choice and the gotcha.
- Turn each mechanical step into a script the document calls, and keep the judgment calls as text.

## Wording

- Give each step a completion criterion the agent can check, and make it demanding: "each modified model accounted for" gets more work than "produce a change list". A vague one invites stopping early.
- If an agent still rushes a step to reach the next, move the later steps behind a hand-off or a subagent.
- Prefer a word the model already knows to a phrase that spells the idea out: a _tight_ loop, a check that goes _red_.
- State the target behaviour. A prohibition puts the banned thing in context, so keep one only as a guardrail you can't phrase positively, next to what to do instead.
- Cut each sentence the model would obey without being told.

## Test it like code

Run a fresh subagent on a fixed task with the change and without it, telling it nothing about a test, on more than one model. Keep the change when the run with it takes the intended path on each. The same run settles whether a sentence does anything.

Adapted from writing-for-agents in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE`).
