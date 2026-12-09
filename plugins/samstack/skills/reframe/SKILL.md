---
name: reframe
description: Reframe a loose ask in the expert's words, with neighbouring fields and the gaps it missed. Run when you want an ask restated before work starts.
disable-model-invocation: true
---

# Reframe

Find the expert words for what the user is asking for, borrow words from neighbouring fields that solved the same problem, then rewrite the ask with them. Adapted from pstack's reframe ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

The user runs this as `/samstack:reframe`; give them the whole method's output.

## The method

Start from the user's own files, code and words, not a summary.

If the ask could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that tells it apart from the others. Then work the most likely one, and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of the ask it names, one real project, paper or system that uses it that way, with a link, and what it lets you ask an agent for.
2. Pick 2 or 3 neighbouring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what the ask didn't mention but should care about.
4. Rewrite the ask with the new words.

Open every link and confirm it uses the term that way, because a citation that doesn't hold up misleads the next reader. Cut any you can't confirm. No padding.
