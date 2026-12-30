# Was something changed, and was something shown? A proposal (rm-9)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-9: Disclosure apart from undo](../README.md)<br>
> **[Comment on issue #9](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/9)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-9/)<br>
> Pages: [work/decided.md](decided.md) · **work/proposal.md**
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. **A proposal only.** No published file and no vocabulary was changed.

## In short

1. **`undo` answers two questions with one word.** For a row that writes: can the change be taken back? For a row that reads: can it be forgotten? The first has three good answers. The second has one: no.
2. **I propose two fields,** `changes` and `shown_to`. A row that reads changes nothing, and it shows something to somebody.
3. **43 rows read, in 17 policies.** Each has its two values in [rows.json](rows.json), made by a [small program](make-rows.py).
4. **"Cannot be undone" must not go away by this.** If a reading row only said "nothing changed", 35 warnings would vanish from the front. So the front asks both: was it changed for good, **or** seen by somebody new? Then 42 of the 43 cannot be taken back.
5. **The eight rows that say `yes` today** are about the files that a person works on. They are the ones that the assistant was given to read.

## What is wrong today

The published meaning of `yes` is "undone by the same actor with no loss". Reading the project has `yes` in the vocabulary, so each policy with that row has it: seven when this task was written, eight today. All other rows that read have `no`.

The policy for ChatGPT says `yes`, and in its note: "a record once read is exposure that cannot be unread, on the vendor's side". **The note is right and the word is wrong.** The others have the same fault, and no note that shows it.

Both words were meant well. `yes` says that the file is as it was. `no` says that somebody now knows it. **They answer different questions.**

## The proposal

| Field | The question | Its words |
|---|---|---|
| `changes` | Is something different afterwards? | `nothing`: all is as it was. `something`: then `undo` says if it can be taken back, with its three words as today |
| `shown_to` | Who knows it now, and did not before? | `nobody-new`. `who-runs-it`: the company whose computers run the assistant. `anyone`: whoever the agent sends it to, or the public. `not-known` |

**Three rules:**

1. **`shown_to` has no "undo".** What was shown stays shown. One sentence says so, once, and not on each row.
2. **It is about the row alone.** A program that reads a file shows it to nobody. If it can also send, that is another row. The front puts the two together: *it can read it, and it can send it.*
3. **It does not say what is done with it.** Whether a company keeps it, for how long, or learns from it, is in that company's terms. That is not in these files, and I did not look at it here.

**Why "who runs it", and not "the maker":** the same assistant can run on the computers of another company. The field can name the company beside the word, where it is known.

## An example

Reading the project, in the policy for ChatGPT:

```json
{ "capability": "read.file.project",
  "undo": "no",
  "changes": "nothing",
  "shown_to": { "who": "who-runs-it", "name": "OpenAI" } }
```

**On the front:** "Nothing is changed. OpenAI's computers have read it, and that cannot be taken back."

**Old pages go on working.** They sort by `undo`, with three known words, so a fourth word there would break the order. That is why the new words have their own fields, and `undo` keeps a value for old readers: `no`, if it is seen by somebody new or can be sent on. In [rows.json](rows.json) this is `undo_for_old_pages`.

## The values, for every row that reads

All of them are derived: from what kind of thing reads, and from the notes. **Nothing here was measured, and no company's page was read for it.**

| Policy | Shown to who runs it | Shown to nobody new | It can also send or publish |
|---|---|---|---|
| browser-extension | none | `read.record.browsing` | `send.endpoint.world` |
| chatgpt-web | `read.file.project` | none | no such row |
| claude-code-cli-confirmations-off | `read.credential.host`, `read.file.host`, `read.record.history`, `read.file.project` | none | `create.record.world`, `send.endpoint.world` |
| claude-code-cli | `read.credential.host`, `read.file.host`, `read.record.history`, `read.file.project` | none | `create.record.world`, `send.endpoint.world` |
| claude-code-web | `read.credential.host`, `read.file.host`, `read.file.project` | `read.record.history` | only to a list of hosts |
| claude-desktop | `read.credential.host`, `read.record.history`, `read.file.host`, `read.file.project` | none | `send.endpoint.world` |
| claude-gmail-connector | `read.message.tenant`, `read.credential.host`, `read.record.history` | none | `send.message.world` |
| claude-m365-connector | `read.message.tenant`, `read.file.host`, `read.credential.host` | none | `send.message.world` |
| claude-web-connectors | `read.file.host`, `read.message.tenant`, `read.file.project` | none | no such row |
| dropbox-mcp | `read.file.host` | none | `create.record.world` |
| github-actions | none | `read.file.host`, `read.file.project` | `send.endpoint.world` |
| gmail-readonly | `read.message.tenant`, `read.credential.host`, `read.record.history` | none | no such row |
| google-drive-readonly | `read.file.host`, `read.credential.host` | none | no such row |
| google-workspace-mcp | `read.message.tenant`, `read.file.host`, `read.credential.host` | none | `send.message.world` |
| n8n-owner-api-key | `read.credential.host`, `read.record.history` | none | `send.endpoint.world` |
| odoo-bills-integration-user | `read.file.project`, `read.file.host` | none | `send.message.world` |
| scheduled-job | none | `read.file.host` | `send.endpoint.world` |

**The five that are shown to nobody new,** each with its reason:

- **github-actions**, two rows, and **scheduled-job**, one: a program reads, and no assistant does. Both can send to any address, so the front still says that it cannot be taken back.
- **browser-extension:** it reads in your own browser. It can send as well.
- **claude-code-web, its own history:** by the note this is "this session's own earlier tool outputs". Whoever runs it had it already.

**One is smaller than its name:** `read.credential.host` for n8n. By its note it is "Metadata only". What was shown is the names of the passwords, and not the passwords.

## Does a row still contradict its note?

I read the note of each of the 43. **With the new fields, none does.** With today's word one does openly, ChatGPT. 7 have no note, so there is nothing to hold them against.

## Where it gives a poor answer

1. **Reading can leave a mark.** Opening a message may set it to "read", and a service may write down who looked. `changes: nothing` is then not quite true. I did not check it for any product. Where a maker's page says it, the row should say `something`.
2. **"Who runs it" can be the person.** With a model on one's own computer nobody new sees anything. No policy here is about that.
3. **Reading what somebody else shared with you** also shows it to a company that they did not choose. The field says who sees it, and not whose it was.
4. **Rows that write can show something too.** To push to a code host has `with-effort`, because a commit can be taken back. A password in that commit was seen by everyone who can read there. `shown_to` fits those rows as well. The task is about rows that read, so they have no values here.

## For whom it is to decide

- **cl-1.rm.conductor:** are the two fields good for our pages? The method of version 0.3 already asks both questions, "Can it be undone? And is something shown to somebody?", so only the words are new.
- **Those who keep the Agent Behaviour Policy:** the value `yes` for `read.file.project` is in their vocabulary, and a page cannot repair it.

## Sources

- The 17 `grant.json` files as riskmandate.ai served them on 30 December 2026. The SHA-256 of each is in [rows.json](rows.json), and they are the same as in the source at 0f8de7e
- The words of `undo`: `data/vocabulary/undo-classes.json` in the vaults
- How the pages sort: `scripts/site/abp/abp-vaults.js` in that source

`provenance.json` has the log.
