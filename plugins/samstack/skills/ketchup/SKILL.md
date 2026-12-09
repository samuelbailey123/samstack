---
name: ketchup
description: "Catch the user up on what changed and list every call waiting on them, decidable from the reply alone. Use for 'catch me up', 'what did I miss', 'what's waiting on me', or a return to a long session."
---

# Ketchup

Catch the user up on what changed in this chat since the last message they wrote before the catch-up request, and help them understand each change, not only where it stands. Then lay out every call waiting on them so they can make it from your reply alone. Adapted from pstack's ketchup ([cursor/plugins](https://github.com/cursor/plugins)), MIT, Copyright (c) 2026 Lauren Tan: see `LICENSE`.

Notifications and subagent results are not the user's messages. Assume they remember their last message and nothing after it.

Write the way one person catches another up: plain words, short sentences, no jargon. Say what changed for the user, not how you did it: "the tests pass", not "CI is green". Leave out hashes, file paths, commands, build numbers and test counts unless the user needs one to act. Call each PR, branch or agent by a name the user would know, not a label you invented. If a fact needs context to make sense, give the context or leave the fact out.

## Gather what changed

Keep this turn read-only. Make visuals only from what you already have: do not change code, start an app or a job, or post anything. Collect your own work since that message, reports from subagents, and messages from anyone else in this chat. Check the current state of each PR, check run, ticket or agent this chat touched. Check each number you will show against the facts it comes from, and say so when you correct one.

An action item is a call or step only the user can take, such as a product choice, an approval, an irreversible action, or access you lack. Include any still waiting on the user, even one raised before their last message. Work you can still do yourself is not an action item. List only real calls, since an invented one costs the user a decision for nothing. A step the user did not ask for and the work does not need is not an action item, unless it is irreversible and waiting on the user: give it one line and no visual.

One call can cover many items, such as each PR in a set awaiting merge. For each item, collect its link, what it changes for users, the evidence behind your pick, its risk, and your pick. Write "unknown" for a fact the call needs that you do not know. Leave out a link you do not have.

## Write the reply

Spend words on the calls, not on the story. Keep what happened under 100 words, not counting pictures, and shorter when less happened. Leave out work that changed nothing for the user. Give each item about 30 words. The reply grows with the number of items: two items need well under 150 words in all, not counting pictures, and thirty need far more. Keep every item whole rather than cutting to a word count: a count in place of a list, or a link in place of an item, leaves the user unable to decide. A link can add depth, but the reply alone is enough to decide.

Open with one short sentence that names what waits on the user, or says nothing does. The action items give the detail. If nothing happened and nothing waits on the user, say so and stop.

Then show what happened, pictures first. Embed the screenshots the work produced, then any diagram that explains a change. Then sum up in one short bullet per thing the user asked for: what came of it, and whether it is done, still running, failed, or not checked. Write each line the way you would say it out loud: "Search was slow from a missing index", not "Search review: done". Name any bug found and fixed on the way. Each line stays true when read alone. Mark something done only once nothing waits on the user, since a false done is the line they act on, and leave out anything the action items say. Under the summary, give at most three short lines that change what the user knows or has to do. Then name in one line any work left that you can do yourself.

Then list the action items. Ask the call the user owns, such as merge, approve or pick, and give your pick. A step you would take first goes in your pick. So does anything that has to happen first, and anything that cannot be undone. Give the number or link of each PR, issue or agent a call is about, also in a call between options.

Fit the shape to the call. A call about one item is one bullet: the call, your pick, what it changes for users, the evidence behind your pick, and its risk, with the item named once. When items share a call, write the call and your pick once, then give each item its own bullet, riskiest first: its link and name, what it changes for users, the evidence behind your pick, and its risk. Name an item's pick only where it differs from the call's. Give each item's risk even when it is low, such as "Low risk: only the colors change." Say what waiting costs only when it is more than a delay, such as a deadline or lost data.

For a call between options, give every option the work weighed, each with what it gets the user and what it costs, and the current state when there is one. Those costs are the call's risk, so add no separate risk line. When the screenshots above show the options, write each option's gain and cost under its screenshot.

## Visuals

A visual is a picture: a screenshot, a Mermaid diagram, a chart or diagram you can render from facts you have, or a recording. A Markdown table is not a visual, even with before and after columns.

When something is easier to grasp as a picture than as sentences, draw it: how a design or system works, a PR stack or dependency chain with each PR's state, a before and after of a fix, or options side by side. Draw only what connects; a status list, a list of action items or unconnected boxes reads faster as text. Give each fact once, in text or a visual, so the reply stays short.

Keep each visual small enough to read at a glance: at most six boxes, with at most eight words in each. Write labels as plain words a person would say, not tags like "Tests: pass". A fact that needs a sentence belongs in the text, or nowhere.

Embed screenshots inline when the change is visible, not only as links. If a visible change has none, mark its summary line "No screenshot yet," and say there what changed on screen. Draw diagrams from facts you have: a Mermaid diagram for how things connect. Use only numbers you measured and screens you captured, because the user decides from them. Link only artifacts that exist.

For a catch-up as a short subtitled video, call the Skill tool with "samstack:ketchup-video".
