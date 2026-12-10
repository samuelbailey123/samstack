# Correcting the mistakes a repo keeps seeing

Reached from [`SKILL.md`](../SKILL.md) when asked to find and stop the mistakes agents repeat in a repo. Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles.

## Find the classes

Read commits, reverts, review comments, CONTRIBUTING.md, comments that justify a workaround, and any notes or memory kept on the repo. Corrections made in chat never reach git, so search the recent session transcripts for where the user told an agent it was wrong. Group what you find. A class counts once it has happened twice.

## Land each fix

Fix each class at the highest level that works, as [`SKILL.md`](../SKILL.md) ranks them.

- Land the check first, with today's offenders in a baseline file that the check reads and fails on if it grows. Later PRs clean them up and shrink it.
- One small PR per class, the most frequent first.
- Prove each check fails on a real past mistake, with the same command locally and wherever the repo's gate runs.
- An exception goes on the offending line with a reason and an expiry date.

Report each class with its evidence, the level you picked, and why a higher one didn't work.
