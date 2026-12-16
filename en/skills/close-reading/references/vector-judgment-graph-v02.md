# Optional argument map

Use this map when a premise affects several conclusions and readers want to combine conditions or revisit the evidence. Skip it for ordinary reading. Extend this empty structure as needed, populate it from the material, and validate it before use.

```json
{
  "schema_version": "vector-book-0.2",
  "conservation_contract": {},
  "split_knobs": [],
  "inline_seams": [],
  "background_nodes": [],
  "parked_branches": []
}
```

## Identify what can change

- Link `conservation_contract` to the verified source inventory. Record coverage and verification methods for the original text, figures, tables, and notes. Keep the original fixed across all reader selections.
- In `split_knobs`, give each premise a unique `knob_id`. Identify the proposition with `premise_key` and record its provenance in `origin`. List available conditions, their ranges, the affected sections in `coupled_sections`, and the judgments that depend on the premise in `dependent_node_ids`.
- In `inline_seams`, give each judgment a unique `node_id`, a section `section_id`, a source location `anchor_block`, evidence links `evidence_refs`, and dependencies `linked_split_knobs`. Store the observation in `observed_fact_zh`, the claim under review in `target_claim_zh`, and the missing step in the reasoning in `missing_bridge_zh`. Retain these field names for compatibility when working in English.
- Use `background_nodes` for reference material. For each inactive line of inquiry in `parked_branches`, assign a unique `branch_id` and record its associated `node_id`, status, and brief description. Keep these branches searchable and exclude them from default judgments.

## Check dependencies

Follow a question to its evidence, then follow the evidence back to the questions that use it. Reuse the source identifier and record its distinct role in each judgment. Pausing one line of inquiry leaves the source available to others. Count shared evidence only once when paths converge.

Store the rules separately. Specify necessary conditions, alternatives, mutually exclusive combinations, and exceptions. Retain source IDs wherever records share an origin. The map identifies judgments that may change. Check the rules and evidence to determine how they change. Assign weights only with quantitative support.

Follow the links from each premise to the affected judgments and back from each judgment to its premises. Verify that IDs are unique, references resolve, locations are reachable, and both directions agree. For recurring dependencies, specify the order of evaluation and the stopping condition first. Circular references cannot supply missing evidence.

## Support reading and questions

Readers should be able to read straight through and inspect evidence and changes at the relevant passage. To answer a question, use the map to find affected judgments, then return to the source. Keep unresolved questions visible in both modes. Check individual changes, combinations, and reversals against the original and the rules. Unrelated material should remain unchanged.
