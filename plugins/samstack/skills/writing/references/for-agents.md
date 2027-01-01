# Claude Code skill discovery

- The name and description are available before the skill body loads. References linked from the body are separate files.
- `disable-model-invocation: true` limits a skill to explicit invocation. Shared reference files can still be linked directly.
- A bare name can resolve to a user skill, a built-in or a plugin skill. Removing a user skill can expose a built-in with the same name. A plugin prefix such as `samstack:writing` disambiguates it.

Adapted from writing-for-agents in [mattpocock/skills](https://github.com/mattpocock/skills) (MIT, see `LICENSE`) and pstack's no-prose in [cursor/plugins](https://github.com/cursor/plugins) (MIT).
