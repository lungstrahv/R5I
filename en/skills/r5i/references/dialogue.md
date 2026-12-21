# Reading a conversation for new questions

Use this when tracing how a discussion unfolded, finding questions in interviews or comparing what readers noticed. For a quotation, a word list, an earlier question or a specific edit, go straight to the request. Stay within the permitted material. For a short exchange, one observation may be enough.

## Follow each person through the record

Distinguish the speaker, their role at the time, words they quote and views they report. A person can change roles. Several people can share a title. A title alone cannot identify the same speaker across sessions.

Set the replies aside briefly. What was this person trying to do? What did they try or accept, where did they pause or change course, and what did they return to after other topics intervened? If the name or notation changed, check the object, purpose and conditions. Repeated hesitation, restarts or abandoned attempts can help explain a choice. For an inferred intention, keep a plausible alternative and ask what would distinguish the two.

## Put the exchange back together

One reply can pick up the speaker’s earlier commitment and answer someone else’s question. Find both passages. What did each person think was at issue? What actually happened next? Names, promises and quotations can point further back than the previous turn. Leave an unanswered question open.

Check which instructions, examples, quotes and prompts were available at the time. Who supplied each step first? Distinguish an initial suggestion, a prompted response, a restatement and use in a different setting. A gap or a change in wording alone cannot show independent recall. With an excerpt, limit claims to the first appearance you can see. Later use tells you little on its own about the original motive.

**Keep the provisional reading and the passages behind it.** To find what drove the discussion, hold the goal and other conditions steady and imagine removing one step. Which exchanges would still be needed? Which would change or disappear? Compare an alternative already in the record if possible. Separate shared requirements from steps specific to one route and confusion caused by wording. Treat the removal as hypothetical.

## Check what the first reading missed

Choose one or two checks where the explanation leaves a gap or hides a detail. Common words can set the scope of a claim. If a word merely leads back to a known question, record the location.

| Read together | What to check |
|---|---|
| One speaker returning to a topic and any earlier prompt | What had others supplied before each return? After setting quotations aside, which step did the speaker add? |
| The same words and each person’s purpose | What is one person promising? What decision is the other making? Which later action would distinguish the readings? |
| Word order, a qualifier or an unusual detail and a premise | Who or what does the qualifier cover? Change one condition and look for a counterexample. |

In this fictional exchange, Lin coordinates bookings and Jo leads a group.

> **Lin** — I’ll hold the east hall for you. I can confirm after you reply.
>
> **Jo** — I replied. Can I send the notice now that the hall is on hold?
>
> **Lin** — I got your reply. The hold I offered still stands. I need a head count before I confirm.

At first, Jo seems to be waiting for confirmation. Look again at each speaker’s part.

- **What did Lin promise?** “After you reply” sets an order. It leaves open whether a reply is enough. Lin later specifies the head count.
- **What did Jo want to know?** Even someone who knows the booking is unconfirmed might ask about sending a notice during a hold. The question alone cannot establish a misunderstanding.

Imagine there were no holds. Lin would still need the head count. Only the question about sending a notice *during a hold* would disappear.

Together the two conditions suggest another question. **How long will Lin hold the room without a final head count?** The exchange gives no deadline. If the hold expires first, Jo may need to discuss arrangements sooner.

## What is supported, and what is new to whom?

Check the passage, subject, date and conditions first. Which step does the evidence support? Is there a counterexample or independent support? Then choose the relevant comparisons and state the cutoff for each.

- **Against the source**, distinguish an existing answer, a question raised by separate clues, an unresolved discrepancy and a verified new finding. Anticipating a later answer can be useful even when the full record already contains it.
- **Against a previous reading or map**, what would still be missing without this check? What changes? Rephrasing a single source adds no independent evidence.
- **Across answers**, group equivalent questions by meaning and check what material and prompts each reader had. A unique observation can already be in the source. Several readers can uncover the same new connection. Leave missing comparisons open.

Report the differences that matter and where to find them. A new question may still be unverified. A familiar fact may matter most. Rank only when asked, using the existing [six considerations](thread-map.md#which-question-comes-first). Give novelty no separate score. Use `via` for the clues that raised a question and `needs` for the evidence a judgment depends on. Checking the current question gives no permission to expand the task. Try [an extra question](optional.md) only on request.

## Optional checks for longer transcripts

Read short exchanges directly. For segmented material, [cross.cjs](../scripts/cross.cjs) can locate passages to compare. It needs Node.js 18.3+ with `Intl.Segmenter` for the selected language. The script reads only standard input. In an authorized private directory, prepare a UTF-8 JSON array in chronological order.

```json
[
  {"id":"a","who":"Lin","part":"venue","text":"I’ll hold the east hall for you. I can confirm after you reply.","act":"promise"},
  {"id":"b","who":"Jo","part":"notice","text":"I replied. Can I send the notice now that the hall is on hold?","act":"ask","to":["a"]},
  {"id":"c","who":"Lin","part":"notice","text":"I got your reply. The hold I offered still stands. I need a head count before I confirm.","act":"clarify","to":["a","b"]}
]
```

Give each passage a unique `id`, an identified speaker `who`, a discussion segment `part` and the original `text`. Use nonempty strings with no padding around IDs or labels. Keep uncertain identities separate. If you cannot tell who is responding to whom, read the exchange by hand. Optionally supply an observed action in `act` and earlier IDs the passage explicitly addresses in `to`. For a pure quotation, set `quote: true` and use the person posting it as `who`. Check authorship separately. Split quotations from the speaker’s own words.

Replace `r5i` with the skill directory. In a shell with input redirection, run

```sh
node r5i/scripts/cross.cjs < dialogue.json
```

In PowerShell, use

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 dialogue.json | node r5i/scripts/cross.cjs
```

- `returns` finds recurrences across segments for one speaker. Lin uses “hold” in a and c. Hits keep original forms and supplied `to` links. Check the record for prompting.
- `shifts` locates a term or formula pattern under different `act` labels. “Hold” appears in a promise, a question and a clarification. The meaning may still be the same.
- `joins` finds turns that refer back both to the speaker and to others. Here c resumes a and answers b. Pure quotations contribute no terms or outgoing replies. An explicit reply to a quoted post keeps that target and lists it under `quoted`.

English is the default. Use `--locale en` or `--locale zh`. The tool matches words of two or more characters containing a letter, ignoring case, pairs of adjacent single Han tokens (`pair`) and simple fractions (`shape`). For example, `xy/8` and `ab/8` share `AB/8`, while `xx/8` gives `AA/8`. It accepts slash notation and simple forms such as `\frac{xy}{8}`. Both parts must contain only ASCII letters or digits, with a letter somewhere in the fraction and at most 16 characters including the slash. Segmentation varies by runtime and slash-separated words can match by accident. Matches locate passages. They cannot establish equivalence, dependency, intent or novelty. Check context even when nothing matches. For document counts see [the word coverage tool](optional.md#when-counts-help).
