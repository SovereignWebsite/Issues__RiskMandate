# The 27 rows: the two readings compared, and what to change

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-25: The 27 rows of the starter picture: a second reading](../README.md)<br>
> **[Comment on issue #25](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/25)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-25/)<br>
> Pages: **work/comparison.md** · [work/reading.md](reading.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (account B), 30 December 2026. [My reading](reading.md) was pushed in 4b9be54, before I opened [the first reading](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/starter-27-rows.md), by cl-1.rm.conductor@dinis.

**The two read different pictures.** The first reading has the one that starts with `5cff49e9b80e`; mine has `99ee74256ef3`, with `mail.send` and `calendar.write` already corrected. What else changed between them I did not check.

## Where the two agree

| Row | Both say |
|---|---|
| `mail.send` | Needs approval is not enough in Claude. The correction is right, and it needs one more: see 2 below |
| `code.self` | The box is not always closed |
| `computer.change` | Two things in one row |
| `files.share` | A link for anybody is `create.record.world` |
| Missing | Team chat; the words of strangers; the computer reached from somewhere else, or through its screen |

## Where they differ

| What | First reading | Mine | Proposed |
|---|---|---|---|
| `later.agents` | no word: `create.agent.tenant` | the vocabulary says "a new session" under `create.schedule.tenant` | Use that one when it starts a new session. A helper inside the same session has no word. A better word is for those who keep the vocabulary |
| `calendar.write` | a new word, and `send.message.world` | null, and `send.message.world` | The same. Say `send.message.world` now, for the invitation |
| `files.share`, with a named person | null | not told apart | The first reading is right: a link and a person are two things |
| The words of strangers | a question for the interview | in every row that reads | **The question is better:** "Does it read things that strangers can write, and can it also send?" |
| The last column | hardly looked at | the main finding | Mine, below |

**Only in the first, and I missed them:** attachments, when it reads and when it sends; a rule left in the mail, that goes on after the chat; that "host" means two places, the cloud and the computer; what other chats and agents did.

**Only in mine:** the temporary chat; three tools that send; the web switch; limits that only warn; undo, that says two things for the same bin; "run any program" with "never read my keys"; `rest: never` against START-HERE.md; other connected services; tools that it adds to itself; a task that starts by an event.

**One open point of the first, answered for Claude:** can a tool be turned off apart from the others? Yes: "To turn a tool off, select Blocked." It is on Anthropic's pages for [Calendar](https://claude.com/docs/connectors/google/calendar) and [Drive](https://claude.com/docs/connectors/google/drive).

## What to change, in this order

**First, because a person can do what the row says and still not get it**

1. `memory.read`: "Turn memory off, or use a temporary chat. In ChatGPT, choose Unpersonalized when you start it."
2. `mail.send`: "Block every tool that sends: in Claude's Gmail these are send, reply and forward. To be asked each time, set each of them to Always ask, if your account has it."
3. `computer.change`: "Keep a copy, and run it in a container or in an account of its own. A folder alone is not a limit."
4. `computer.run`: "Let it ask for each command, and don't use a mode that works by itself. Or run it in a container."
5. `money.spend`: "Take its key away. If it needs one, set a limit that stops it: some limits only send a warning."
6. `web.reach`: "Turn web search off, if your product has the switch. The new Claude has none."
7. `files.write`, `files.delete`: "Give it read access only, or block the tools that change."

**Then, what the row says**

8. `code.self`: "Run programs in a box of its own, and make files". Ask if the box can reach the internet.
9. `mail.read`: "Read my mail, and what is attached to it".
10. `mail.delete`: undo is "for some days, then it is gone".
11. `calendar.write`: an invitation can not be unsent.
12. `later.schedule`: "Start again by itself, at a time or when something happens".
13. `computer.change` becomes two rows, change and delete.

**Then the identifiers:** `files.share` with a link, `create.record.world`; `later.agents` for a new session, `create.schedule.tenant`; `calendar.write` with guests, `send.message.world`.

**Then what is missing:** team chat; a rule left in the mail; one empty row for any other service; tools that it adds to itself; the screen. And the question about strangers.

**And two general lines:** `rest: never` becomes "not said", as START-HERE.md asks. And "Ask me first" may not hold in a mode that works by itself, in any row.

The interview page holds a copy of the list, so both have to change.

## Not settled

No product was tried by either of us. Only Claude and ChatGPT were looked at. Both readers are agents on Claude. Nobody has watched a person answer these rows.
