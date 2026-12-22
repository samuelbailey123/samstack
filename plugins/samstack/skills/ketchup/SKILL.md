---
name: ketchup
description: "Catch the user up on what changed and list every call waiting on them. Use for 'catch me up', 'what did I miss', 'what's waiting on me', a return to a long session, or a 'ketchup video'."
---

# Ketchup

Catch the user up on what changed since the last message they wrote before this request, then lay out every call waiting on them so they can make it from the reply alone. Adapted from pstack's ketchup and ketchup-video ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

Notifications and subagent results are not the user's messages; assume they remember their last message and nothing after.

## Gather

Read-only: change no code, start nothing, post nothing. Collect your work, subagent reports and others' messages since then. Check the live state of every PR, check, ticket and agent this chat touched, and check each number against its source (say so when you correct one).

An action item is a call only the user can make: a product or taste choice, an approval, an irreversible step, access you lack. Include ones raised before their last message that still wait. Work you can do yourself is not one, and never invent one. For each: link, what it changes for users, evidence for your pick, risk, your pick; "unknown" where you don't know.

## Write

Plain words, said the way one person catches another up. Say what changed for them ("the tests pass"), not mechanism; no hashes, paths, commands or counts unless they need one to act. Name PRs, branches and agents by names they know.

1. **One sentence:** what waits on them, or that nothing does. If nothing happened and nothing waits, say so and stop.
2. **What happened**, under 100 words: screenshots the work produced and any diagram first, then one bullet per thing they asked for, saying what came of it and whether it is done, running, failed or unchecked. Done only once nothing waits on them. Name bugs fixed on the way. At most three lines on what changes what they know, then one line of work left that you can do.
3. **Action items**, ~30 words each, kept whole however many there are. Use the host’s question control when a decision is needed. Ask for the decision with your recommendation first, including anything that has to happen first or can't be undone. One item: one bullet with call, pick, user effect, evidence, risk. Shared call: state call and pick once, then one bullet per item, riskiest first, each with its risk even when low ("Low risk: only the colors change"). Between options: each option's gain and cost, which are its risk. Say what waiting costs only when it is more than delay.

## Visuals

A visual is a screenshot, Mermaid diagram, rendered chart or recording; a Markdown table is not one. Draw only what connects (a system, a PR stack with states, before and after, options side by side), at most six boxes of at most eight plain words. Embed screenshots inline; mark a visible change without one "No screenshot yet". Use only measured numbers and captured screens; link only artifacts that exist. Each fact once.

When they ask for a video, follow [references/video.md](references/video.md).
