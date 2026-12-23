---
name: skill-maintenance
description: Learn from a useful step or a mistake in actual work. Use the brief and feedback to decide whether to fix one result, keep an example or change a rule. Review handoffs, test changes and retire outdated guidance.
---

# Evolve

**If the Thread Map is enabled**, follow [the R5I workflow](../r5i/references/resume.md) even for one turn. Use `r5i/scripts/resume.py` with `start` for the first version, then `read` and `save` on later turns. Never substitute a handwritten file.

Start by asking [what is worth keeping](references/templates-and-exemplars.md#what-is-worth-keeping), trace an error, or review and simplify instructions. Follow the usual maintenance process for one-off implementations, fixed interface specifications, and externally maintained tools. Without permission to edit or save, limit the response to recommendations.

## Decide how far the change should go

1. Revisit the user's goal, the materials available at the time, the instructions in effect, the actual deliverable, and the specific feedback. Identify the step that affected the result. If something went wrong, trace it to the first divergence. Consider missing evidence, a misunderstanding, conflicting rules, a missed step, or a presentation problem. Look for evidence that distinguishes plausible explanations.
2. If the problem affects only this deliverable, fix it there. With the user's consent, save a useful one-time lesson in a private reference record. Include the conditions under which it applies and its limits. Keep conversations, source drafts, and preferences out of reusable files unless the user agrees to their inclusion.
3. Consider a standing rule when the same problem recurs or a focused test shows that the approach generalizes. Check existing coverage first. Specify when to act, what to do, and when to stop. If the gap arose during execution or handoff, address it there first.
4. For a problem spanning several skills, trace the shortest chain of dependencies. Identify who produces the content, who uses it, and who returns the result. Give each requirement one authoritative home. Check that references, templates, instructions, and acceptance checks still agree. Keep local preferences local.

## Keep everyday instructions useful

Check for name conflicts. Keep the short name, a precise description of when to use the skill, essential steps, boundaries, and delivery criteria in `SKILL.md`. Put detailed checklists and templates in `references/`. State when each is useful and link to it from the main file with a relative path. Store maintenance history and reader feedback separately so routine use can skip them.

When several tools share a skill, identify who maintains the authoritative copy, where each tool reads it, and which files may be synchronized. Respect the current tool's permissions. Check versions before and after changes to prevent an older copy from overwriting newer work.

For public releases, include only reviewed general guidance, fictional examples written for public use, and blank templates. Keep personal experiences, source materials, private maintenance records, and old tasks with names or numbers changed outside the release directory.

Assemble a public release in a separate directory from an explicit list of general materials. Inspect the manuals, default prompts, file names, links and extracted contents. Keep personal installations and maintenance history intact and maintain them separately.

## Test changes and retire rules

Before reading a proposed rule, derive an observable success criterion from the original request and sources. Find a similar task where the rule should stay inactive. To attribute an effect, compare results with and without that rule under otherwise matching conditions where possible. Separate self-review, reader preference and demonstrated understanding.

- For writing changes, assess willingness to keep reading and accuracy of understanding separately. For decisions or procedures, keep the setting constant and vary one condition that could change the conclusion. To test interactions, compare each condition alone with the combination.
- Keep an ordinary task that already worked well. Check whether the change hinders exploration, distracts from a clear request, loses a necessary qualification, or adds unnecessary steps. Test changes separately where possible. When you test several changes together, draw conclusions only about the combination.
- When a rule affects delivery scope, read the finished work alongside the delivery message. Check that the work preserves the original meaning, essential conditions, and requested analysis. Verify that the editor corrected any errors they introduced. If a finding outside the brief could materially affect how the user understands or uses the work, the message should identify its location, evidence, and implications. Avoid adding commentary or follow-up questions just to fill a section.
- Changes to standing instructions that affect every task require appropriate authorization. First reproduce the issue and run ordinary tasks as regression checks in a separate read-only environment. If this is infeasible, explain the limitation and leave verification open.
- Use the results to keep, narrow, or withdraw a rule. A broader rule may cover the same need, or repeated tests may show that the problem has disappeared. In either case, consider removing the redundant rule, check downstream references, and record the reason and conditions for reinstatement.

Use the [maintenance forms](references/templates-and-exemplars.md) when a record is useful. Report what changed, the supporting evidence, what remains untested, and the scope of the impact. Stop when the original issue is resolved, ordinary tasks show no known regression, and all references are reachable.
