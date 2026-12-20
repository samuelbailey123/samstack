# samstack

Coding principles for Claude Code, packaged as one plugin: stability, verification loops, git, security, code quality, parallel work, design and fan-out, state-machine checking, catch-ups, writing for people and agents, interface design for web and Mac, TypeScript, measuring, and reframing and sharpening a loose ask. Each skill states the principle, and its `lessons.md`, where it has one, holds the mistakes that taught it.

The way of working behind it: a change is proven by a check that has been seen to fail on a planted break, the fastest of a lint, a test, or a run of the real thing on made-up data (`samstack:testing`); a PR merges once its pre-PR hook has passed, with no CI gate in front of it; a red `main` is re-run once, then fixed forward in a new PR; a correction becomes a check, not a paragraph. Take what fits and cut what doesn't: the skills are plain Markdown.

| Path | What it is |
|---|---|
| `.claude-plugin/marketplace.json` | The marketplace, listing one plugin |
| `plugins/samstack/.claude-plugin/plugin.json` | The plugin |
| `plugins/samstack/skills/<name>/SKILL.md` | One skill, with its `references/` and `lessons.md` beside it |
| `plugins/samstack/kit/` | The [starter kit](plugins/samstack/kit/README.md) another repo installs: pre-PR hook, lint runner, six lints |
| `.githooks/check` | What the pre-push hook runs |
| `.githooks/public-check` | The owner's gate before publishing: no private names in any file or any commit |
| `LICENSE` | MIT |
| `NOTICE` | Credit for the adapted skills |

Skills load as `samstack:<name>`, for example `samstack:stability`.

## When to reach for which

Their descriptions carry these triggers, so Claude picks them up on its own. Say the name to force one.

| Situation | Skill |
|---|---|
| “Make it better”, “feels slow” or “polish this” when the outcome is still implicit | `make-it-better` |
| A build adds a module, an interface or a schema, and the first shape that comes to mind would stick | `architect` |
| Two shapes you can't rank without seeing them built, or a one-way door | `arena` |
| A large migration or an ambitious multi-part change with no narrower playbook, or work reviewed after stepping away | `figure-it-out` |
| The same edit or check across many files, repos or cases | `swarm` |
| A High change (auth, billing, secrets, signing, CI and hooks, migrations, crypto) needs its adversarial pass, or "tear this apart" | `interrogate` |
| A flow with retries, races or a protocol, or an ordering bug that shipped twice | `statechart` |
| Coming back to a long or multi-agent session: "catch me up", "what's waiting on me" | `ketchup` (`ketchup-video` for a slide video) |

`statechart` ships its own scripts: they need Node 22.18 or later (or Bun or Deno), and TLC with Java, from `mise` or from `TLA2TOOLS` and `JAVA`.

## Install

```
claude plugin marketplace add samuelbailey123/samstack
claude plugin install samstack@samstack
```

Both manifests leave out `version`, so every commit to `main` is a new version, and `claude plugin update samstack@samstack` picks it up.

To work on the skills, add the marketplace from your clone instead (`claude plugin marketplace add <path to the clone>`). A marketplace added from a local folder loads its files fresh every session, so a merged change is live with no update step.

## Where it comes from

These are one developer's working rules, so some read as opinionated: an agent does the whole job without stopping to ask, and the checks that gate a change run on the author's machine before the PR. [CONTRIBUTING.md](CONTRIBUTING.md) says how to change them.

`reframe`, `sharpen`, `writing`, `typescript`, `measuring`, `architect`, `arena`, `swarm`, `interrogate`, `figure-it-out`, `statechart`, `ketchup` and `ketchup-video` are adapted from [pstack](https://github.com/cursor/plugins) by Lauren Tan (MIT, licence kept beside each skill), and points from other pstack skills are folded into `code-quality`, `parallelism`, `stability` and `testing`. `apple-design`, `frontend-design` and parts of `architect` and `writing` come from other authors under their own licences. [NOTICE](NOTICE) lists each one. The repo layout follows [pstack-claude](https://github.com/michael-denyer/pstack-claude).

MIT licensed: see [LICENSE](LICENSE) and [NOTICE](NOTICE).
