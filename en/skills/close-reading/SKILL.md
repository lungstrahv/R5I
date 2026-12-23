---
name: close-reading
description: Read across passages, figures and sources to explain a question, test an interpretation or revise a conclusion. Use for close reading, attribution, comparison, conditional reasoning, a readable HTML preview or an annotated source package.
---

# Read

**If the Thread Map is enabled**, follow [the R5I workflow](../r5i/references/resume.md) even for one turn. Use `r5i/scripts/resume.py` with `start` for the first version, then `read` and `save` on later turns. Never substitute a handwritten file.

## Start with the reader's question

For a question about a sentence, number, or argument, read the relevant passage along with its context and notes. Answer directly where the evidence allows and identify any step that still depends on inference. For a translation or summary, deliver the requested text. A full source package is optional.

Investigate as deeply as needed. Let the brief determine what belongs in the finished work. When paraphrasing, preserve the author's judgments, recommendations, caveats, and citations. If the brief calls for editorial judgments, show the evidence and reasoning behind them. Correct your own misreadings. If a doubt arises from the original itself, preserve the author's meaning and leave the uncertainty intact.

Use the reader's recollections as leads. Keep separate records of those recollections, the source itself, the author's explanation, and your inferences. When asked why something happened, find an observation that plausible explanations predict differently. Check it within the authorized scope. Say what the check clarified, what remains unresolved, and what further observation could settle the question.

## Reconsider the interpretation

Look for a connection that could change the answer. The same term may refer to different things, or independent sources may shed light on the same point. Check each passage in context and try a competing reading. Identify the evidence that changes the interpretation and any judgments that still have independent support.

For a follow-up worth keeping, link the question to the passage, figure or claim that prompted it. Make the question findable from that point too. Several questions can share one source. Reuse existing entries in a Thread Map and revisit only the conclusions that depend on a changed link. For a simple question, give the answer and its basis directly.

For an example of how a different arrangement can reveal a connection, see [Comparing the plum records](references/audit-and-scenario-checklist.md#comparing-the-plum-records). To plan a comparison or a conditional view, try a sample on your own or with `reading-design`. If a reader's question cannot be expressed, check the definitions and evidence first.

## Delivering an HTML preview

A preview can be the whole assignment. Answer ordinary questions directly. Lay out a real passage with a nearby heading, caption or note first. Match typography, spacing and alignment across elements at the same level. Keep captions with figures and headings close to what follows. Use labels and placement to distinguish editorial notes from original text.

Keep a layout that works. Otherwise start with the [base stylesheet](assets/preview.css). Follow its notes on the viewport, body and local scrolling, and inline the rules you use. Build from source and rebuild after corrections. Even for a single page, open it at desktop and narrow widths. Use the [preview checks](references/audit-and-scenario-checklist.md#preview-checks) on dense passages, figures, tables, controls and any expanded content or search results. State what you could not test. Stop here for a preview alone. Apply the same checks to the preview in a full source package.

## Prepare a complete source package

Confirm the edition, scope, permitted sources, and delivery format. If needed, use `task-brief` to clarify the brief. Close Reading & Analysis remains responsible for content and evidence.

1. **Respect the form of the original.** Preserve the sequence wherever it carries meaning. Keep definitions, notation, referents, and cross-references easy to find where readers need them. Distinguish each speaker from anyone reporting their words. Skip translation when the original already suits the audience. Inspect the layout to decide which areas allow reliable text extraction and which require an image. Document the limits of optical character recognition (OCR). Handle confidential material only as authorized.
2. **Preserve the source.** In `canonical_ledger.json`, list text blocks, figures, tables, captions, marginal notes, and footnotes in their original order. Give each a stable ID, location, source fingerprint, and verification method. Compare extracted text character by character. Retain legible images of the original wherever needed. Store translations, OCR output, and editorial text separately. Keep the original intact.
3. **Store annotations separately.** In one or more annotation files, link each summary, translation, explanation, figure note, citation, and rationale to its source location. A summary should tell readers what the passage says. Maintain each fact once and reference it wherever needed. Attribute comparisons and inferences to the editor who made them. Use plain language for reader-facing labels and reserve internal keys for software.
4. **Check the reasoning.** Before writing or reviewing annotations, figures, tables, reading guides, or scenarios, use the [evidence checklist](references/audit-and-scenario-checklist.md) to check each conclusion against its sources. Preserve the scope, citations, shared premises, and competing explanations readers need to compare the evidence themselves. For linked conclusions, consider the [optional argument map](references/vector-judgment-graph-v02.md).
5. **Build a preview.** Generate a simple HTML page from the source files. Readers should be able to read the original continuously, locate summaries, view captions, and follow claims back to evidence. Include reflow, bilingual views, search, and scenarios as agreed. Correct errors in the relevant source files, rebuild, and check again. Never patch generated pages by hand.

## Verify and deliver

First read through the preview and compare its contents and structure with the original. Then check the text, figures, tables, citations, authorship of notes, and reading order across page breaks. Check both static pages and content that appears on interaction for duplicate IDs, broken links, unreachable search results, and leftover placeholders. If you use `write-and-revise` to revise English editorial prose, recheck the meaning and strength of each judgment.

For an independent review, give the reviewer both the original and the actual deliverable. Record when only self-review was possible. After a source change, repeat the affected checks and replace the old results.

Use the [blank handoff form](references/examples.md) to list the source ledger, annotations, rules, images, build entry point, and HTML preview. Record each relative path and SHA-256 hash. Freeze the verified version. If the user only wants the frozen source package, deliver it here. For an offline reader, hand off the package to `reading-design` or the person handling presentation for read-only use. If the package contains an error in fact, attribution, or evidence rating, correct it at this stage, verify it again, and freeze a new version.

For translations, summaries, and full packages alike, report findings outside the brief separately in the delivery message if they could materially affect how the user understands or uses the work. Give the source location, evidence, and likely impact. At handoff, pass these findings directly to the person who will respond to the user. Keep them out of the frozen annotations.
