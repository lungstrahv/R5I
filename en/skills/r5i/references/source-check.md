# Checking a quotation against its source

For verbatim replies, recorded statements and direct quotations, use the [source checker](../scripts/source_check.py) to read the authorized original. The user’s selection, host or importer sets the scope before seeing the draft. The check runs regardless of the model’s confidence. Keep summaries, translations and interpretations separate. Check just the direct quotations in them.

## From a source to a file

This example uses a fictional gallery notice. A quotation alone needs no map unless the Thread Map is enabled. The scripts use the Python 3.9+ standard library. Work in an approved private directory and replace `r5i` with the installed skill directory. Do not create files without permission. If the original is missing, available only as an image or inaccessible to the checker, say what remains unverified.

1. Have the source provider place the original bytes in `hall.sources/notice.txt`. For this exercise the entire file reads “Open Friday afternoon.” without the quotation marks or a final newline. In real work, take the selected file or trusted export directly. A transcription by the person writing the answer cannot stand in for the source.
2. Save the following as `selection.json` in the same directory. This selection covers the entire notice. Run `lock` to pin the version and range. The command refuses to overwrite a lock.

```json
{"quotes":{"notice":{"file":"notice.txt","who":"Gallery"}}}
```

```sh
python -B -X utf8 r5i/scripts/source_check.py lock hall.sources/selection.json hall.sources/v1.json
```

3. To keep the notice in a map, save the following as `start.json`. Supply the judgment and let the program fill in the original words. If you also supply `text` for `notice`, it must match exactly. Every entry in the lock is required even if the draft omits the `source` flag.

```json
{"mode":"start","why":"Verify the opening notice","add":{"notice":{"source":true},"day":{"text":"When does it open?","now":"Friday afternoon.","needs":["notice"]},"ask":{"text":"Is it open that evening?","via":["notice"]}}}
```

```sh
python -B -X utf8 r5i/scripts/resume.py hall start < start.json
python -B -X utf8 r5i/scripts/resume.py hall audit
```

See [Resuming turn by turn](resume.md) for PowerShell input. For a map named `hall`, `start` looks for `hall.sources/v1.json` automatically. To add quotes in version N, create `hall.sources/vN.json` for that batch of new entries before the usual `read` and `save`. Existing active sources are rechecked. Each lock covers the entries planned for that version. Register trial-only quotes again when adopting them.

4. Deliver one quotation. Pass `--map hall` to check the active map entry too. Omit that option for a standalone lock. The `write` command creates a new file, reads its actual bytes back and reopens the source. Run `check` on the final file before handoff, after edits or when the file already exists.

```sh
python -B -X utf8 r5i/scripts/source_check.py write hall.sources/v1.json reply.txt --map hall
python -B -X utf8 r5i/scripts/source_check.py check hall.sources/v1.json reply.txt --map hall
```

## Excerpts, conversations and multiple quotes

- To quote “Friday” alone, add `"mode":"span","start":5,"end":11` to the notice selection. Count Unicode code points from zero, including the start and excluding the end. Spaces, punctuation, case, line endings and combining marks count. Keep the scope fixed even if the draft is shorter.
- A trusted conversation export is a UTF-8 JSON array. Use only authorized messages and unique IDs. Match the message ID, turn and role together. The speaker comes from `author`, falling back to the role. For plain text, the trusted selector supplies `who`. The program cannot verify identity. Omit the mode and offsets for a whole message. For exact repetition, use `exact` with explicit bounds. A conflict with a simple repetition request needs review.

```json
[{"id":"m1","turn":"t1","role":"user","author":"Jo","text":"Repeat Open Friday afternoon."}]
```

```json
{"quotes":{"line":{"file":"messages.json","message":"m1","turn":"t1","role":"user","mode":"exact","start":7,"end":29}}}
```

- For quotations in prose or footnotes, make a separate delivery lock. Add `"template":"draft.txt"` alongside `quotes`. Write the surrounding prose in the template, using `{{notice}}` for the passage or `{{@notice}}` to include its registered speaker. Use each ID once in the order listed, with distinct IDs for separate excerpts. The template is pinned. Omissions, reordered slots and template edits require a fresh check. Other quotation marks may produce `review_hints` only. Check manually supplied names, interpretations and claims separately.

## When something differs

**Found the original for an old map?** Prepare a separate lock outside the map using the existing entry IDs. Run `python -B -X utf8 r5i/scripts/source_check.py compare-map hall.sources/v1.json hall`. It compares selected `text` values and reports the first difference and affected claims. Entries in `no_historical_binding` had no registered source. Matching words cannot establish historical authorship. This check leaves the map and receipts untouched.

- `verify` checks the saved history. `audit` rereads the active registered sources without writing. Older maps can continue unchanged. See `unbound` for entries without registered originals. Avoid `read` with read-only access because it writes a receipt.
- The first difference gives a one-based position and both code points. If only the delivered copy differs, correct that file and recheck it. If a source conflicts with the record, inspect the claims in `impact.review` reached through `needs`. Keep the questions in `prompts` separately. No dependency was found for `unaffected`. Missing links remain possible. Leave unresolved versions and ranges pending.
- For an approved correction, register the new source under a fresh ID. Keep the original wording. On an `update`, put `"withdrawn":"reason for withdrawal"` in the old entry’s `edit`. Remove downstream reliance on it. Use other support or withdraw the conclusion. Explain affected entries that stand unchanged in `review`. Try to recover a missing file before considering withdrawal.
- `check`, `write` and `audit` return 0 on success, 1 for a different delivery and 2 for a pending check. An `audit` with no active registered source returns 3. A failed map write creates no successful version. Deliver the checked passage only while that file remains unchanged.

With approved user and assistant exports, run `python -B -X utf8 r5i/scripts/source_check.py scan users.json replies.json` to compare turns. Supply at most one message per side per turn, using separate message IDs. This advisory scan can miss a request or flag an ordinary instruction. The script does not intercept chat messages before sending.

**Storage.** Originals, locks, templates and maps are plain text. Use dedicated private folders outside skills, public repositories and automatic sync. Keep selections and locks under the control of a trusted party. Sources and templates must be regular UTF-8 files in the same directory as their lock. Links are rejected. Keep the sibling `.sources` folder when moving a map. A digest can detect version changes. It cannot prove that the first selection or its interpretation was correct.
