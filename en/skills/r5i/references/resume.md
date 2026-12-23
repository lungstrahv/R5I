# Resuming turn by turn

**Use `scripts/resume.py` whenever the Thread Map is enabled, even for one turn.** Keep unrelated inquiries separate. Use the [Thread Map](thread-map.md) to trace questions to evidence and open issues before deciding what changed. Ordinary replies and relayed messages need no map unless one is requested.

**Check permission to write.** Keep versions only on request or under an existing project agreement. Use a separate approved private directory per inquiry, outside the skill package and public repositories. Keep only what is needed. Input, receipts and maps are plain text. Keep them out of commits, uploads and automatic sync. Permission to save a proposal gives no permission to act on it.

- **Read-only access.** Open the latest `map.md` and the originals directly. Avoid `read`, which writes a receipt. When tools are available, `verify` checks without writing.
- **No script or no write access.** Explain what could not be saved and why. You may summarize findings in the reply. Never pass off a manual note as a saved map or reconstruct a missing version from memory.
- **New map.** With permission, choose a directory that does not yet exist. Keep sources and temporary inputs outside it. Run `start` once to create the directory and save version one. Do not run `save` again on that turn. If starting from notes, read them first and retain their wording, location and version. Never invent receipts.
- **Existing map.** Run `read` at the start of each turn and review the previous version. Before replying, combine the changes into one `save` with that receipt. Use `carry` for an unchanged turn. Report success only after `start` or `save` returns a version path and digest.

**Recording a direct quote?** Prepare the [source lock](source-check.md) before `start` or `save`. Use `{"source":true}` for the registered entry. The program supplies its original `text`. Use `audit` to recheck active sources. The field `quote` locates a previous entry only. Keep the private sibling `.sources` directory when moving the map.

## Choose how to record this turn

Each row starts from the same map. The log cover says A, so both entries are provisionally A’s. No correction has been adopted.

| What the user says | What to record | What carries forward |
|---|---|---|
| “What if both entries were for B?” | `trial` tests the change | Keep A provisionally. The trial and its new questions stay on the trial page. |
| “Keep using the current record for now.” | `carry` leaves entries untouched | Keep A provisionally. |
| “Both entries are for B. Apply the gardener’s correction.” | `update` applies only authorized changes. Recheck affected claims. | Use B for both entries. |

To extend a trial or adopt part of it, find its page in the index and reassess on the latest active map. A trial alone cannot establish a correction.

## Keep your own record

Use nonempty single lines for text. IDs can contain letters, digits, dots, hyphens and underscores.

- `why` records this turn’s trigger or source. Each version opens with its own reason. Keep standing conditions and duties with their sources in the relevant entry or use `add` to record them separately.
- `add` creates entries. Keep original wording in `text` and the current judgment in `now`. Preserve origins and add corrections separately. Use `via` for what prompted a question and `needs` for what supports a judgment. Say in the entry which conditions must hold together, which suffice alone and which relationships remain unclear.

**From the second turn on, locate the passage first.**

- `focus` names an active entry on the previous map.
- `quote` copies at least four consecutive characters from its `text` or `now`. If the field is shorter, copy it in full. This locates the entry. Check the original source to verify the quotation.

**When something changes, follow `needs` through both the old and new maps.** If one inference is withdrawn, keep original questions and independent evidence. Follow earlier versions back to the source when the current view is unclear. Flag gaps.

- Use `edit` for `now` and `needs`. Only an approved withdrawal of a registered source can also set `withdrawn` with a reason. If the list of dependencies changes, edit it even when the conclusion stands.
- `review` covers only affected entries that stay unchanged. Explain why each one stands. Omit edited, new and unaffected entries. The tool cannot judge the reasons or detect missing links.

## Try four turns with a fictional map

[resume.py](../scripts/resume.py) uses only the Python 3.9+ standard library. In an approved private workspace, save the four UTF-8 examples as `start.json`, `trial.json`, `carry.json` and `update.json`. In the commands, replace `r5i` with the installed skill directory and `garden-map` with a new map directory. Quote paths containing spaces.

**Turn 1, start.** Use only the chart and log in `start.json`. Preserve the wording of each question, source or claim in `text`. Keep the current view in `now`. Use `needs` for support and `via` for what raised a question. Give each independent question its own ID.

```json
{
  "mode": "start",
  "why": "The editor supplies Figure 1 and the log.",
  "add": {
    "chart": {"text": "Figure 1. A reached about 80% bloom on March 16 last year and March 9 this year."},
    "log": {"text": "The log cover says A. First flowers on March 5 last year and March 4 this year."},
    "tree": {
      "text": "Do both first-flower entries belong to A?",
      "now": "Provisionally A from the cover.",
      "needs": ["log"]
    },
    "gap": {
      "text": "How long from first flower to full bloom on A?",
      "now": "Provisionally 11 days last year and 5 this year.",
      "needs": ["tree", "chart", "log"]
    },
    "early": {
      "text": "Did at least one stage come earlier for A?",
      "now": "Yes. Either stage alone is sufficient.",
      "needs": ["tree", "log", "chart"]
    },
    "claim": {
      "text": "Does this log show that A’s first flower was seven days earlier?",
      "now": "No.",
      "needs": ["tree", "log"]
    },
    "who": {
      "text": "Who logged the first flowers?",
      "via": ["tree"]
    }
  }
}
```

**Turn 2, try.** In `trial.json`, change the tree ID provisionally. The answer to `early` holds, now supported only by Figure 1. Change its `needs`. The question `claim` still calls for the ID and the log, and the answer is still “No.” Explain why in `review`. The tree question prompted `who`, but the answer can stand independently.

```json
{
  "mode": "trial",
  "why": "Try B for both years.",
  "focus": "tree",
  "quote": "Do both first-flower entries belong to A?",
  "edit": {
    "tree": {
      "now": "Assume B for both years.",
      "needs": []
    },
    "gap": {
      "now": "If both are B’s, A’s intervals are unknown."
    },
    "early": {
      "now": "Figure 1 independently shows full bloom on A seven days earlier.",
      "needs": ["chart"]
    }
  },
  "review": {
    "claim": "If both entries are B’s, the log has no first-flower dates for A."
  }
}
```

**Turn 3, carry.** In `carry.json`, the active map still provisionally identifies A. The trial stays on its own page, linked from the next version.

```json
{
  "mode": "carry",
  "why": "Revisit the trial without adopting it.",
  "focus": "tree",
  "quote": "Do both first-flower entries belong to A?"
}
```

**Turn 4, adopt.** Use the new correction as evidence in `update.json`. Read the latest map and relevant trial first. Recheck under current conditions. A trial alone cannot establish the correction.

```json
{
  "mode": "update",
  "why": "The editor accepts the gardener’s correction.",
  "focus": "tree",
  "quote": "Do both first-flower entries belong to A?",
  "add": {
    "note": {
      "text": "Gardener’s note. Both entries are B’s. Dates unchanged.",
      "via": ["log"]
    }
  },
  "edit": {
    "tree": {
      "now": "Both entries are B’s.",
      "needs": ["note"]
    },
    "gap": {
      "now": "A’s first-flower dates are missing. Intervals unknown."
    },
    "early": {
      "now": "Figure 1 independently shows full bloom on A seven days earlier.",
      "needs": ["chart"]
    }
  },
  "review": {
    "claim": "Both entries are B’s. Neither can establish a shift in A’s first flower."
  }
}
```

Run one command at a time in a shell with input redirection. After each `read`, inspect the output and replace the next `TICKET` with the receipt you just received.

```sh
python -B -X utf8 r5i/scripts/resume.py garden-map start < start.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < trial.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < carry.json
python -B -X utf8 r5i/scripts/resume.py garden-map read
python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET < update.json
python -B -X utf8 r5i/scripts/resume.py garden-map verify --rounds 4
```

In PowerShell, replace the lines containing `<` with pipelines like these. Change the filename and receipt for each subsequent save. Use the same `read` and `verify` commands as above.

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -Raw -Encoding UTF8 start.json | python -B -X utf8 r5i/scripts/resume.py garden-map start
Get-Content -Raw -Encoding UTF8 trial.json | python -B -X utf8 r5i/scripts/resume.py garden-map save TICKET
```

## Verify, move and recover a map

- Each successful write adds a version and prints the path to `vN/map.md` and a digest. Keep each version’s `event.json`, `map.md` and `sha256` together with the root `reads/` directory. On a stale receipt, reread and merge. Complete any missing review. After a failed save, check the directory before claiming success. Restore missing or damaged originals. Never restart under the same name to bypass checks.
- When moving a map, include `reads/` even if empty. If you independently confirm there was only one version and its empty directory was lost in transit, recreate the empty `reads/` with permission and verify against the separately retained first digest. Otherwise restore the originals. Never invent receipts.
- Use `verify --rounds N --head HASH` with a separately counted number of turns and the digest retained at the last write. The surviving files alone cannot reveal the loss of an entire final version. Verification checks consistency of saved records. It cannot establish that every turn was saved, a reader understood a passage or an inference was sound.
