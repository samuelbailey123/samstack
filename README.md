# samstack

Eight reference skills for Claude Code. Each skill links to supporting material in the plugin or in the project documentation. Repository checks and merge policies live in the project that owns them.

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

| Skill | What it covers |
|---|---|
| `testing` | Regression checks, product verification and performance measurements |
| `code-quality` | Types, concurrent writes, logging and recurring defects |
| `git` | Branches, commits, PRs, worktrees |
| `stability` | Changing something that is running |
| `interrogate` | Reviewing input, state, access and recovery |
| `writing` | Technical documentation and skill discovery |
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
