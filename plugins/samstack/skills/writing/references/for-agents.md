# Writing for agents

Reached from [`SKILL.md`](../SKILL.md) for a document an agent reads: a skill, `CLAUDE.md`, `AGENTS.md`, a prompt, or a doc behind a pointer.

## Cost

Always-loaded text (a `CLAUDE.md` line, a skill description) costs context every turn. Each extra document costs the human memory of when to reach for it. Spend either only when it changes behaviour.

## Pointers

A skill description is a pointer: its wording, not its target, decides whether the agent reads on. Say what the material is and give one trigger per case, leading with the firing word. When an agent missed material, sharpen the pointer before inlining.

## Skill invocation

- **Model-invoked** (no `disable-model-invocation`): the description stays loaded so the agent and other skills can reach it. Use only when the agent or another skill must reach it.
- **User-invoked** (`disable-model-invocation: true`): no context cost; only a typed `/name` fires it, and no other skill can. The description becomes a one-line human summary.
- Reference two user-invoked skills both need lives in a plain file both point at.
- A bare name resolves to a user skill, then a built-in command, then a plugin skill. Before deleting or renaming a skill, check whether a built-in shares its name (`code-review`, `simplify`, `init`, `loop`, `schedule`, `security-review`, `run`): the deletion unmasks it, so write every reference with its plugin's prefix.

## What goes where

- Inline what every run needs; put what some runs need behind a pointer.
- Leave out what one command finds (`package.json` scripts, `--help`, the layout). Write down the unwritten convention, the reason, the gotcha.
- Turn mechanical steps into a script the doc calls; keep judgment as text.
- Give each step a checkable, demanding completion criterion ("each modified model accounted for").
- State the target behaviour; keep a prohibition only as a guardrail, beside what to do instead.
- Cut each sentence the model would obey untold.

## Test it like code

Run a fresh subagent on a fixed task with and without the change, told nothing about a test, on more than one model. Keep the change when the run with it takes the intended path on each.

To prune, run the same task with the text and without it, about three times each, graded by a check or by a reader who can't tell which run had it. Write down beforehand how much better the longer version has to do; if it falls short, delete the text. Read the transcripts for which files each run opened: a doc no run opened needs a better pointer or deleting, and a run without the text that found it anyway doesn't count.

Adapted from writing-for-agents in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE`); pruning from pstack's no-prose ([cursor/plugins](https://github.com/cursor/plugins), MIT).
