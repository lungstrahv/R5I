# Optional attention · A rare detail and a supporting premise

Checking wording and premises in a [conversation](dialogue.md) can correct the main answer. Go straight to a requested term or count. For candidate terms alone, include source sentences and locations. If the user chose a term, start there.

Use the method below only if the user asks for a follow-up from an overlooked detail or a premise. Try it once after the main answer, in this turn. Keep the first choice, reasons and conditions for switching. If there was no ranking, stay with the topic. Check what the user limited.

- **“Give me just one question.”** Choose one and stop.
- **“We can check only one thing. Once you’ve picked it, use a rare term to suggest another question.”** Keep the original check. Leave the extra question open for the user.

## Two passages, one possible question

1. **Find a detail.** Use only permitted material. Define a document and a cutoff. Remove copied prompts, answer options, boilerplate and duplicate passages from the same original. Count documents containing a term. Set aside the highest group, including ties. The user can change the cutoff, choose another term or skip this step. Check synonyms, negation, quotations and hypotheticals in context. With too little evidence or a complete tie, read directly and avoid frequency claims.
2. **Find a premise.** Work back from the claim. Which step would fail if one statement were removed? Is there independent support? A common expression can supply the premise. Filtering affects where you start. Keep all sources and evidence. Respect explicit exclusions.
3. **Vary one thing.** Use the detail to test a boundary or exception. Cite both passages, label the assumption, identify a check and say what each answer would change. Distinguish silence, denial and evidence of absence. Flag a new test of an old question. Stop if the question is redundant, answered or unrelated.

Suppose A says “The garden opens daily. Visitors can enter through the east gate.” First answer whether the garden opens on Saturday. B says “Garden notice. Repairs at the east gate on Saturday.” On request, add “Will the east gate still admit visitors during Saturday’s repairs?” The route in A depends on access. Repairs might or might not close the gate. Drop the east-gate directions if it closes and keep them if it stays open. Neither result alone changes the garden’s stated hours.

When [keeping versions](resume.md), use `via` to link an independent question to both passages. Put only actual dependencies in `needs`. Keep hypotheses tentative. Revisit the [six considerations](thread-map.md#which-question-comes-first) with new evidence or a request to rank again. A follow-up gives no permission to start another investigation or read other conversations.

## When counts help

Read by hand or use the bundled [terms.cjs](../scripts/terms.cjs) with Node.js 18.3+ and `Intl.Segmenter` for the chosen language. It reads only standard input. In an authorized private workspace, prepare `documents.json` in UTF-8. Give each document a unique nonempty string `id` and cleaned `text`.

```json
[
  {"id":"A","text":"The garden opens daily. Visitors can enter through the east gate."},
  {"id":"B","text":"Garden notice. Repairs at the east gate on Saturday."}
]
```

Substitute the installed skill directory for `r5i`. In a shell with input redirection, run

```sh
node r5i/scripts/terms.cjs --max-df 1 --pick repairs --pick garden < documents.json
```

In PowerShell, use

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 documents.json | node r5i/scripts/terms.cjs --max-df 1 --pick repairs --pick garden
```

`df` counts documents and `count` counts occurrences. “Garden” is in both documents, so it appears in `top`. “Repairs” is in one and `chosen` returns B’s sentence. `omitted` explains missing selections. Omit `--pick` for all candidates. The default cutoff is one document. Raising it still excludes the highest group. English is the default in this edition. Choose `--locale en` or `--locale zh`. The tool lowercases tokens of at least two characters and keeps original sentences. Word boundaries can vary by runtime. Check short words, split phrases and missed terms in the source. Counts alone cannot establish the premise.
