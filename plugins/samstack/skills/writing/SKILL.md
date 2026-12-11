---
name: writing
description: "Write prose followed on first read, without machine-prose tells. Use when writing or tightening docs, PRs or commit messages, or text an agent reads: a skill, CLAUDE.md, AGENTS.md or a prompt."
---

# Writing

Write so a tired engineer understands on the first read. Lead with the answer or decision, then the reason. When editing, keep the meaning and the intended tone.

- Use the real symbol, file, flag or command, and call each thing by one name throughout.
- Name the mechanism or the number: "A column rename fails the build", not "schema changes can cause issues". A sentence that could appear unchanged in another project's docs goes.
- One document, one mode (tutorial, how-to, reference, explanation); split and link rather than mix.
- Instructions are commands, one per sentence, common case first, a warning before the step it guards. Split an instruction over ~20 words and other sentences over ~25.
- Keep "only" and "not" beside the word they change; every "it", "this" points at one obvious thing.
- No "please", "simply", "easy", "quickly"; hedge once at most, with "may".
- When a rule here makes a sentence worse, fix the sentence another way.

For a skill, `CLAUDE.md`, `AGENTS.md` or prompt, also read [references/for-agents.md](references/for-agents.md).

## Tells to cut

- Trailing "-ing" phrases that add no fact ("highlighting...", "ensuring..."). Vague attributions ("experts believe").
- AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant. Abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel.
- "Serves as", "stands as", "boasts", "features" where "is" or "has" works.
- "Not just X, but Y". Ideas forced into threes. "From X to Y" with no real scale. A generic conclusion.
- Chatbot phrases and praise or agreement openers.
- Formatting: bold on every proper noun; a bold label that restates its line; decorative emoji; curly quotes; a colon as a mid-sentence connector; "etc.".
- Headings in sentence case that carry the point. Link text says where it goes.

## Commits, PRs and docs

- A PR body is read in under a minute: what changed, why, the evidence. Link logs, SHA lists and tables instead of pasting them.
- Every count or tree claim is true at the commit that lands it, with the command that regenerates it.
- Product UI strings follow the product's own copy guidelines, not this file.

Adapted from pstack's unslop and technical-writing skills ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.
