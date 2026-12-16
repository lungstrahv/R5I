# Interaction and acceptance checklist

Use this checklist when designing, rebuilding, or testing an offline reader. Exercise each feature present in the actual deliverable.

## Open the finished work

Start with a fresh browser context so cached resources cannot mask missing files. Set that context to offline mode and open the reader from the extracted delivery folder. Check the first screen, contents, main chapters, original material, figures, tables, notes, and notices for omissions. Wait for fonts and images to load. Inspect line width, wrapping, scrolling, obstructions, and legibility.

Compare the opening with an interior page. Predict each destination from its heading and check what opens. On a narrow screen, check whether wrapping suggests an example is a separate step or that a set of choices has a required order. If you have a reference, compare elements doing the same job. Inspect the rendered type, figure numbers, small marks and buttons. Change themes or expand an item and check that icons and labels reflect the new state. For embedded fonts, check licensing, character coverage and fallback.

## Follow the reader's actions

Derive a question from the source before looking at the controls. For independent inputs, hold each one fixed in turn and vary the other. Check single choices, combinations, unknowns and the state on return. Explain any restrictions that follow from the evidence.

- **Navigate between views.** Direct links, refresh, Forward, and Back should restore the right view of the same content. Track the current section, expanded items, search conditions, and reading position together. Wait for asynchronous content before scrolling to a target. Keep targets clear of fixed toolbars.
- **Open and dismiss overlays.** The page, sidebar, and overlay should scroll independently. Move focus into the overlay on opening and back to its trigger on dismissal. Test Escape, clicking outside, the close control, and Back separately. Keep a close control visible at all times on narrow screens.
- **Search.** Each hit should lead to the exact match. Preserve the query and selected position on return to the results list. Clearing the search should restore the full scope. A dismissed results panel should stay closed until the reader reopens it. Give distinct feedback for no matches, content still loading, and empty content.
- **Compare items and explore scenarios.** Explain how the current selections combine. Check what stays fixed as conditions change. Test mutually exclusive choices, simultaneous effects, undoing one change at a time, and resetting everything. Use the same rules across entry points and cross-check results shown in different views.
- **Read the original and its notes.** Check both the original alone and the annotated view. Hiding editorial commentary must leave the original notes visible. Verify figure titles, expanded explanations, search snippets, and link targets one by one. Keep essential context available when an item opens on its own.
- **Use the keyboard and inspect graphics.** Check that focus moves through controls in a logical order and stays visible. Arrow keys and keyboard activation should suit each control. Keep focus out of hidden regions. Give diagram nodes readable names and convey meaning beyond color and hover effects. Allow wide figures to scroll or zoom locally without forcing the whole page to scroll sideways.
- **Check long works and multiple files.** Test startup and scrolling at full size. Confirm that direct links still reach their targets when content loads in sections. Compare content inventories, image counts, and fingerprints across editions. Open the files intended for delivery even if the build preview passed.

**One source, two routes.** Reach the same chart from “first flower” in the original and “full bloom” in the revision. Try returning to each sentence. Trace a question to the log, then start from the log and find the relevant questions. If you corrected a tree label, verify the selected tree and question on return. Ask a reader which claim needs revision and why. Record understanding separately from successful navigation.

## Decide whether the reader passes

Test all three viewport sizes in both themes as specified in the main instructions. Disable transitions and measure text contrast against the actual background. Check enlarged text, narrow-screen toolbars, long headings, image detail, and button hit areas. Record page errors, script errors, and any resources missing offline.

Inspect structure and content first, then exercise the key paths. For each check, record the starting point, action, expected result, and actual result. If a check fails, fix the relevant source file, rebuild, repeat the same steps, and test a nearby normal path. Passing an interaction check requires operating the reader. Source inspection or screenshots alone cannot establish a pass.
