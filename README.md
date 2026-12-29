# samstack

Coding principles for Claude Code, packaged as one plugin: checks seen red, code quality, git, stability, adversarial and security passes, writing for people and agents, and interface design for web and Mac. Each skill states the principle, and its `lessons.md`, where it has one, holds the mistakes that taught it.

There are eight, on purpose. A skill or a line stays only while it changes what a current model does: when the model does it unprompted, or a check enforces it, the text goes.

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

## The skills

Their descriptions carry the triggers, so Claude picks them up on its own. Say the name to force one.

| Skill | What it covers |
|---|---|
| `testing` | Proving a change with a check seen red, verification loops, vetting a measured number |
| `code-quality` | Design, types, logging, idempotency, lean repos, turning a correction into a check |
| `git` | Branches, commits, PRs, worktrees |
| `stability` | Changing something that is running |
| `interrogate` | An adversarial pass where only findings proven by a run survive |
| `writing` | Prose for people, and text an agent reads |
| `frontend-design` | Web interfaces, motion, materials and type |
| `macos-hig` | Native Mac apps and their iPhone companions |

## Install

```
claude plugin marketplace add samuelbailey123/samstack
claude plugin install samstack@samstack
```

Both manifests leave out `version`, so every commit to `main` is a new version, and `claude plugin update samstack@samstack` picks it up.

To work on the skills, add the marketplace from your clone instead (`claude plugin marketplace add <path to the clone>`). A marketplace added from a local folder loads its files fresh every session, so a merged change is live with no update step.

## Where it comes from

These are one developer's working rules, so some read as opinionated: an agent does the whole job without stopping to ask, and the checks that gate a change run on the author's machine before the PR. [CONTRIBUTING.md](CONTRIBUTING.md) says how to change them.

`interrogate` and `writing` are adapted from [pstack](https://github.com/cursor/plugins) by Lauren Tan (MIT, licence kept beside each skill), and points from other pstack skills are folded into `code-quality`, `stability` and `testing`. `frontend-design` and parts of `code-quality` and `writing` come from other authors under their own licences. [NOTICE](NOTICE) lists each one. The repo layout follows [pstack-claude](https://github.com/michael-denyer/pstack-claude).

MIT licensed: see [LICENSE](LICENSE) and [NOTICE](NOTICE).
