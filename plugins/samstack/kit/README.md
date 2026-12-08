# Starter kit

A pre-PR check any repo can take: a pre-push hook, a lint runner and six generic lints. It needs Python 3 and git.

```
<kit>/install <repo>     copy it in; run again to update
<repo>/scripts/check     check HEAD, or the commit you name
<kit>/prove              plant each break in a scratch repo and see it go red
```

| Lint | Refuses | Judges |
|---|---|---|
| `no-comments` | a new comment | added lines |
| `no-silent-try` | a failure dropped with no trace (Swift, JS/TS, Python) | added lines |
| `jobs-have-a-timeout` | a workflow job with no `timeout-minutes` | every workflow |
| `no-pull-request-ci` | a workflow triggered by a pull request | every workflow |
| `contributing-stays-short` | a `CONTRIBUTING.md` over 4000 bytes | when it changes |
| `retired-words` | a word listed in `scripts/retired-words.tsv` | every text file |

A repo adopting the kit fixes its workflows once; its old comments stay until their lines change.

The repo's own build and checks go in `scripts/check-commands`, one `<path globs> :: <command>` per line. A command runs only when the change touches one of its globs. It may run in a fresh checkout of the commit, so it installs what it needs (`npm ci && npm run build`). A repo's own lint is another file in `scripts/lints/` with `JUDGES`, `wants`, `problems` and `PAST` (the mistake it was made for and its fix, replayed every run).

`install` also writes `.houston/ship.json`, which makes the Houston app run the same check before a pull request; without Houston the pre-push hook is the gate.

TypeScript repos get `scripts/eslint-samstack.mjs`: add `eslint`, `typescript` and `typescript-eslint`, spread it into `eslint.config.mjs`, and give `scripts/check-commands` a line such as `*.ts *.tsx :: npx eslint .`.
