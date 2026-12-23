---
name: reading-design
description: Review a reading experience, show a mockup for a new layout or visual redesign, or build a finished offline edition from verified material. Plan the opening, contents, typography, navigation and return from sources.
---

# Design

**If the Thread Map is enabled**, follow [the R5I workflow](../r5i/references/resume.md) even for one turn. Use `r5i/scripts/resume.py` with `start` for the first version, then `read` and `save` on later turns. Never substitute a handwritten file.

Use the brief, draft and feedback to work out why people open the work and what they need to do. If a reference is available, find the relevant edition and the detail worth keeping. Ask only when a choice you cannot settle from the material would change the result. Choose the requested outcome and stop when it is complete.

- **Review a page.** Follow the intended path and identify the location, difficulty and possible fix. If all you have is a screenshot or static mockup, mark the interactions you could not test.
- **Prototype a reading path.** Use a short passage to try a layout or comparison. Specify any missing evidence and the question it could resolve. Work with `close-reading` as needed. Reviews and prototypes can begin before the text is final.
- **Build a complete offline edition.** Verify the frozen source package, build the agreed edition and test the delivered files. For a wording change alone, use `write-and-revise` directly.

**For a new design, layout trial or visual redesign**, follow [the one-screen mockup guide](references/visual-preview.md). First describe the subject, structure, elements, presentation of each and details. Produce, show and inspect one representative image. Stop there if the user only wants the image or wants to choose a direction. If production is authorized, continue unless asked to wait. Skip the mockup for a review, a specific small fix, a text-only plan or an explicit request to skip it. Production still requires a verified source package and tests of the actual edition.

## Design the reading experience

Consider what readers already know, why they are reading, and what they are doing at this moment. Their questions may change as they read. Provide a continuous path that requires no interaction. Let readers open the evidence, compare passages, or check calculations from the relevant point and return to their place with valid selections intact.

For a review, use the existing page. For a new edition, lay out a representative passage first. Read it to decide whether a table of contents, access to the original for comparison, an index, side-by-side views, or other navigation would help. For multiple paths, see [Choosing a reading structure](references/archetype-three-stage-book.md). Use the same original, facts, and rules for every path.

Read just the headings. Try swapping two entries. Distinguish choices readers can make in any order from steps with prerequisites and examples that belong to a single topic. Check what alignment, proximity, numbering and line breaks suggest. A narrative can open with the text. A reference work needs a direct route to an entry. If you use a cover, make the work and the way in clear.

When artwork doubles as navigation, study its strokes, texture and empty spaces. Check for traces of the old shape after replacing it. Try the centre, fine details and edges, then the gaps and neighbouring targets. Allow room for touch without blocking nearby actions. When the task is to compare options, keep the original and show each option in the same setting.

Compare the opening, an interior page and a state reached after an action, using real content. Hide the main artwork briefly. Look for details that hold the work together, down to captions, small marks and controls. A change in type, tone or symbols should help the reader see a distinction. Check the actual glyphs, size and alignment. Keep original material, commentary and controls easy to tell apart.

Set type, line length, spacing and margins for the expected reading distance. On a text page, bring the text into view early and keep tools clear of it. Design light and dark palettes separately. Maintain at least 4.5:1 contrast for body text once transitions finish. Preserve figure details and the meaning of colors. Retain any notices restricting use or distribution and the links or controls needed to reach them.

Try a question the controls do not suggest. Can the reader find the source, vary one supported condition and return with the selection intact? If the path fails, distinguish missing evidence, merged conditions in a rule and a missing control. Refer the first two to the content owner with the location. Fix the third in the design. Respect documented dependencies and keep unknown values distinct from negative answers.

For a review or prototype, you can finish here. Use the first part of the [test record](references/examples.md) to separate observations from suggestions. A working path establishes that the action is possible. Comprehension needs a separate test.

## Verify the source package for production

Check each relative path and SHA-256 hash against the frozen source package manifest. Verify `canonical_ledger.json`, all annotation files (whether combined or split by volume), rule data, images, the build entry point, and the HTML preview. If a file is missing or a hash differs, resolve the version with the content owner before starting layout. Treat the frozen source package as read-only.

Pass findings outside the brief only to the person responding to the user. Unless separately commissioned, keep these findings out of the body, footnotes, search snippets, overlays, and bundled data.

| Issue | Where to make the correction |
|---|---|
| The frozen source package contains an error in the source record, figures, tables, facts, attribution, reasoning, or evidence ratings. | Have the content owner correct the source data, verify it, and freeze a new version. Check the new package against its manifest. |
| The editor's wording is unclear, but the evidence and judgment are unchanged. | Use `write-and-revise` if helpful to revise the English copy used at build time. Compare each sentence with the original meaning. |
| Layout, navigation, interaction, or search fails, or production introduced a content error. | Compare the output with the correct frozen source package. Fix the copy, styles, scripts, or assembly logic in the build sources. |

In all three cases, rebuild from source and retest the affected paths. Never edit generated HTML by hand. If a proposed wording change would alter a factual statement in the frozen source package, seek review from the content owner first.

## Build and test

Maintain styles, interactions, copy edits, and the build entry point separately. Check the syntax of changed scripts before generating the full deliverable. Bundle every resource needed offline. If delivering both single-file and multivolume editions, build them from the same frozen source package and open each edition for verification.

Before delivery, open the actual deliverables in a fresh browser context set to offline mode. Follow the [interaction and acceptance checklist](references/layout-and-interaction-pitfalls.md). Test at least 1440×900, 1024×800, and 390×844 in both light and dark modes. Inspect the overall layout and main content first, then follow specific reading paths. Check static pages and dynamically revealed content for the limits the author placed on each claim and all commissioned annotations. After a fix, rebuild and retest the affected paths. Confirm that the pages work correctly and the console shows no errors.

Use the [blank test record](references/examples.md) to record the version, environment, actions, results, and gaps in coverage. Report browser emulation, physical device checks, screen reader tests, and feedback from actual readers separately. Mark any check you did not run as untested. Identify the current version and known limitations at delivery.

If you discover an issue outside the brief that could materially affect how the user understands or uses the offline reader, send its location, evidence, and likely impact to the person responding to the user. If you are delivering the work yourself, review your findings alongside those received at handoff. Report them separately in the delivery message, checking for omissions and duplicates.
