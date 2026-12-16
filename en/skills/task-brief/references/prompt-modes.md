# Three ways to prepare a prompt

Use the relevant section when handing off a task, tracking linked assumptions, or arranging an independent review.

## Standalone prompt

Read the words that set the direction in their original context. Identify available materials and their locations, the expected result, and the conditions it depends on. If a judgment is disputed, give its basis and plausible alternatives. Specify where this assignment ends and what the recipient can decide. Distinguish content that belongs in the work from significant findings to report separately in the delivery message.

Put proposed rewordings that need confirmation and any key terms you introduced in the drafting notes. Ask the user to decide only matters that would change the deliverable. Use the blank form if helpful, then turn the relevant instructions into natural prose.

| Item | Details |
|---|---|
| Intended user and current purpose | |
| Deliverable and how it will be used | |
| Confirmed requirements and their sources | |
| Available materials, locations, and permitted uses | |
| Observations, interpretations, and possible counterevidence | |
| Choices left to the recipient | |
| Acceptance checks and completion criteria | |

A temporary prompt need not outlive the task. For minor revisions, draft a fresh prompt from the latest result. Move to a Thread Map when repeated revisions affect the same set of conditions.

## Thread Map

Which conditions determine the current approach? If one changes, what still holds? Start with choices that would produce materially different results, then add the reasons for them. The blank structure below needs to be filled before it can support a handoff.

```yaml
occasion: ""
knobs: {}
anchors: {}
diagnosis: []
outputs: {}
if_shifted: []
provisional: {}
branches: []
references: []
revision: []
dispatch: {}
```

### Fill the map

1. In `occasion`, record who will use the work, in what setting, and for what purpose. Give each deliverable in `outputs` a stable key, a scope, and an acceptance check.
2. Give each adjustable condition a key in `knobs`. Describe meaningfully different options in plain English under `levels`. Record the selection in `current` and its source in `origin`. A binding condition with only one feasible value belongs in `anchors`.
3. For each entry in `anchors`, state the requirement, how binding it is, its scope, and its `origin`. Link back to the user's words or a specific source location. Link derived requirements to their parent records. Move additions of uncertain authority to the drafting notes.
4. In `diagnosis`, give separate fields to a traceable observation, the proposed interpretation, and conditions that could invalidate it. Keep the observation usable if the interpretation changes.
5. Each entry in `if_shifted` names the `knob` and target setting `to`. Specify what to revise in `change`, what to defer in `pause`, the constraint keys to retain in `keep`, and the output keys to supply in `deliver`. Add `when` for combined conditions. Test changes separately, together, and after reversal. Record unresolved conflicts. Entry order cannot determine priority.
6. Fill `provisional` only for tentative choices. Record each choice's `origin`, affected output keys in `applies_to`, replacement conditions, and dependencies. On withdrawal, check for independent support downstream. Track deferred options and their status in `branches`. Use `references` to explain which features of a reference you adopted or set aside.
7. If new evidence changes a prior claim, use `revision` to record what you can verify of the earlier claim, the evidence that prompted the change, what changed, and what still holds. For each exploratory direction, note the next step, conditions for continuing, and reasons to pause. Leave gaps in the history open.

### Assign one question from a longer note

The notes ask both when the first flower opened on A and how long it was from B’s first flower to full bloom on A. The user wants only the first question investigated. The brief can say, “Find the first-flower dates for A in both years. Check the tree ID and definition, give both dates with source locations and flag any missing year. Both entries in the old log were reassigned to B. They cannot fill gaps for A.” Keep the cross-tree question with the correction in the working notes.

### Check the deliverables

Assume the brief calls for both A and B. Change one thing per row. Check `change`, `pause` and `deliver` separately.

| Revision | Treatment of A | Treatment of B | Due now |
|---|---|---|---|
| Order | Start here | Do next | A + B |
| Emphasis | Go into greater depth | Follow the original brief | A + B |
| Explicitly deliver only A this round | Follow the original brief | Omit from this delivery | A |

The last row covers this delivery only. Check the brief before deciding whether B is due later.

### Derive the prompt

Check every setting and reference. Change one selection and verify that only dependent parts change. Test combinations, then withdraw a selection and check that conclusions with independent support survive. Every setting must respect the binding constraints.

Write a standalone prompt from the active choices. Carry forward what the user already confirmed. Omit deferred options, unconfirmed assumptions, and the coordinator's `dispatch` record. Use that record separately for permissions, roles, available time, extra resources, and stopping conditions. Attach recipient-specific guidance separately.

If a finding outside the brief could materially affect how the user understands or uses the work, pass the source location, evidence, and implications separately to the person responsible for delivery. Telling the user does not authorize a new investigation.

## Independent review

1. Agree with the user on roles, resources, and how to resolve disagreements. Decide together who may see which materials. Independent review requires separate contexts, traceable original responses, and follow-up planned from the first round's results. If any condition is missing, disclose the limitation. One person can check the items in sequence and describe the method they actually used.
2. Each reviewer reads the originals independently and reports findings, sources, doubts, alternatives, and observations that could change their judgment. Withhold the coordinator's preferred answer during this round.
3. The coordinator compares original responses for factual conflicts, shared dependencies, and differences in terminology. In the second round, pursue only disagreements that could affect the decision. Let reviewers challenge one another's reasoning. Record what changed, why, and which alternatives remain unresolved.
4. Organize the Thread Map by source. Keep confirmed constraints, observations, untested interpretations, and unselected directions distinct. Preserve an index of contributions. Ask a dissenter or someone who did not compile the map to check whether it weakened any grounds for objection. Disclose any missing review. The user chooses the direction.

## Optional checks before handoff

Ask a reader to restate the key requirements and identify their sources. Vary one consequential condition and check whether the expected deliverable changes accordingly. Inspect a detail at the edge of the brief for added restrictions or missing coverage. Use these checks only when they could improve the handoff.
