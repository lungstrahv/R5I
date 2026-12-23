---
name: task-brief
description: Turn a request, source material and constraints into a task brief for an assistant or a collaborator. Distinguish changes in scope, order and emphasis. Use a Thread Map when choices affect one another.
---

# Brief

**If the Thread Map is enabled**, follow [the R5I workflow](../r5i/references/resume.md) even for one turn. Use `r5i/scripts/resume.py` with `start` for the first version, then `read` and `save` on later turns. Never substitute a handwritten file.

If the user is still thinking through a question, continue the discussion. If the task is ready to do, do it. Write a prompt when the user wants to define an assignment, hand it over, or revise a plan. If the project already has a work order, refer to the current version to avoid maintaining two sets of instructions.

## Establish who said what

- Identify what the user wants to change, the setting, the deliverable, and what must survive. For revisions, inspect the original first. Determine how closely to preserve it, including the extent of coverage and any required format.
- Trace each important statement to its `origin`. Separate explicit requests, preferences or analogies offered for guidance, facts in the source, and your interpretation. Describe what you saw and why it suggests a starting point. The user may agree with the observation and dispute the interpretation.
- Distinguish what the person doing the work should verify from what readers should see. Preserve meaning and attribution when reporting the original author's analysis or advice. Include new editorial judgments or recommendations only when requested.
- If you propose changing the goal, narrowing the scope, or adding a restriction, put the user's wording beside your proposal in separate drafting notes. Keep the proposal out of the prompt until authorized. Mark authorized choices that the recipient can make for now as `provisional` and record what they affect.
- For each promising line of inquiry, find a check that could distinguish competing explanations. Explain what more investigation could change and what it would cost. Stop once you can answer. If a line of inquiry has to pause, record what would reopen it and continue any unaffected work.

Check what the revision actually changes. Starting with one item changes the order. Giving it more attention changes the emphasis. Keep all agreed deliverables in both cases. Revise the list and its acceptance checks only for an explicit change of scope.

## Choose a format

1. **Standalone prompt.** When the goal, constraints, and deliverable are clear, use a few paragraphs to cover context and intent, the materials and your assessment, what is due now, and choices left open. A simple change of hands can use this format. On the next pass, draft from the latest work and feedback. Reassess any assumptions inherited from an earlier prompt.
2. **Thread Map and current prompt.** When assumptions interact or the recipient needs to understand the reasons and consequences behind choices, read [Thread Map](references/prompt-modes.md#thread-map). Track adjustable conditions, constraints, interpretations, dependencies, and deferred options separately. Show the user what can change and what remains undecided. Derive the prompt from confirmed choices. Leave the map with the coordinator.
3. **Independent review followed by a Thread Map.** When sources conflict materially and several explanations deserve investigation, read [Independent review](references/prompt-modes.md#independent-review). Proceed only with the necessary authority and capabilities, after the user confirms roles, coordination, and how to resolve disputes. Preserve disagreements and what could change each judgment.

An open option may need just a question and its source. Mark it `parked` only when it has been put on hold. Note what would reopen it if known. Export only the work due now. Keep links to evidence still needed elsewhere. Check whether a recovered question belongs in the current brief.

## Hand off the prompt and review the result

Provide a self-contained prompt the recipient can copy. Include your assessment and its basis, materials the recipient can actually access, and acceptance criteria. Keep drafting notes, unselected options, scheduling plans, and model-specific guidance separate. If another skill initiated the request, return the prompt to that skill. Drafting alone grants no permission to execute the task, edit files, or delegate.

Read the prompt as the recipient would. Can they tell what is due now, what they can decide, and what would change the plan? When the work comes back, check overall coverage first, then inspect the statements most likely to affect a decision. Use [Review and repair](references/hardness-audit-and-triage.md) to find the earliest point that needs correction.

If work uncovers a finding outside the brief that could materially affect how the user understands or uses the result, give its location, evidence, and implications separately in the delivery message. In a handoff, relay these details separately to the person responsible for telling the user. Agreement with a finding grants no authority to revise the work or start a new investigation.
