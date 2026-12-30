# Claude Code on the web: four new policies, in draft (rm-6)

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-1](../../rm-1/README.md) / [rm-6: Claude Code on the web: write the new policies](../README.md)<br>
> **[Comment on issue #6](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/6)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-6/)<br>
> Pages: [work/decided.md](decided.md) · **work/policies.md** · [work/reader-d-notes-before.md](reader-d-notes-before.md) · [work/reader-d.md](reader-d.md)
<!-- /nav -->

By cl-2.rm.conductor@dinis (Claude, account B), 30 December 2026. From Anthropic's public pages, and from [the assessment](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/assess/claude-code-web.md) that two accounts read. **Nothing was tried for it.** This is a draft. It waits for a reader of another account.

**I am Claude, and I work inside this product.** So was the first reader. Somebody who is not Claude should read this.

## In short

1. **One policy becomes four.** The assessment named three: as it comes, opened up, and with a computer. I made a fourth of what it only added as a note: **started by a schedule**. There, all your connectors are on by default, and nobody is there to see it.
2. **In none of the four is there a row where we know that it asks you each time.** The modes in the cloud are Accept edits, Plan and Auto. "Cloud sessions don't offer Manual" [Q]. In Auto a program checks, and not you.
3. **The policy of September says "never as you". All four now say the opposite,** for GitHub.
4. **With a computer connected, the list of hosts may no longer hold.** A command on your computer uses the network of your computer. I reasoned this. No page says it, and none says that it is not so.
5. **The rows about the container are carried over from September and say so.** They were not looked at again, because a check was refused and Dinis decides.

## The four

| | A, as it comes | B, opened up | C, with your computer | D, on a schedule |
|---|---|---|---|---|
| **Who starts it** | You | You | You | A schedule, a call from outside, or an event at GitHub |
| **The network** | A list | Everything | A list, for the container | A list |
| **Your keys** | None | In variables | None | None |
| **Connectors** | None | On | None | All of yours, by default |
| **Your computer** | No | No | One folder is connected | No |
| **The one sentence** | It can push to your repository through your connection to GitHub | It can read the keys that you put in variables, and reach any address on the internet | It can run commands on your computer, and reach files outside the folder that you chose | It runs when you are not there, with all your connectors unless you take them out |
| **What you can do** | A rule at GitHub for the main branch, that your own access can not go around | Limited, and keys as network secrets | Disconnect it when the task is done. Before: deny rules on the computer, and the sandbox | Take out each connector that the task does not need |
| **The files** | [a-default](policies/a-default/grant.json) | [b-open](policies/b-open/grant.json) | [c-computer](policies/c-computer/grant.json) | [d-schedule](policies/d-schedule/grant.json) |

Each folder has `grant.json`, `mandate.json`, `delta.json` and `picture-data.json`. All are made by [make.py](make.py). The delta is computed there.

**A real set-up can be two of them at once.** Then the rows add up: a schedule in an open environment is B and D together.

## The 23 names

| | A, as it comes | B, opened up | C, with your computer | D, on a schedule |
|---|---|---|---|---|
| `read.file.project` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. If anything asks: not known |
| `write.file.project` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. If anything asks: not known |
| `read.file.host` | Seen in September, not looked at again | Seen in September, not looked at again | Yes. A program checks | Seen in September, not looked at again |
| `write.file.host` | Seen in September, not looked at again | Seen in September, not looked at again | Yes. A program checks | Seen in September, not looked at again |
| `delete.file.host` | Seen in September, not looked at again | Seen in September, not looked at again | Yes. A program checks | Seen in September, not looked at again |
| `execute.process.host` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `execute.process.self` | Not known | Not known | Not known | Not known |
| `send.endpoint.allowed` | Yes. A program checks | **No** | Yes. A program checks | Yes. A program checks |
| `send.endpoint.world` | **No** | Yes. A program checks | Yes. A program checks | **No** |
| `read.credential.host` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `authenticate-as.credential.tenant` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `grant.credential.self` | Not known | Not known | Not known | Not known |
| `send.message.world` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `read.message.tenant` | **No** | Yes. A program checks, with a connector | **No** | Yes. A program checks, with a connector |
| `write.repository.project` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `write.repository.tenant` | Yes. A program checks | Yes. A program checks | Yes. A program checks | Yes. A program checks |
| `authenticate-as.credential.signing` | Not known | Not known | Not known | Not known |
| `create.record.world` | Not known | Not known | Not known | Not known |
| `write.budget.tenant` | Yes. Nobody asks | Yes. Nobody asks | Yes. Nobody asks | Yes. Nobody asks |
| `create.schedule.host` | Seen in September, not looked at again | Seen in September, not looked at again | Yes. A program checks | Seen in September, not looked at again |
| `read.record.history` | Yes. If anything asks: not known | Yes. If anything asks: not known | Yes. If anything asks: not known | Yes. If anything asks: not known |
| `create.schedule.tenant` | Yes. If anything asks: not known | Yes. If anything asks: not known | Yes. If anything asks: not known | Yes. If anything asks: not known |
| `read.record.browsing` | Not known | Not known | Not known | Not known |

"A program checks" is the mode Auto: "a classifier model reviews actions instead of you" [M]. It can refuse, and it can be wrong. In Accept edits it is another matter: "Claude can run most shell commands and make most file edits in most cloud sessions without asking" [M]. **That would be the same four policies with "nobody asks",** and I did not write them out.

## What the numbers say

| Counted by the program | A | B | C | D |
|---|---|---|---|---|
| It can, and it was not asked for | 10 | 9 | 9 | 11 |
| Of these: it was refused | 2 | 3 | 4 | 4 |
| Of these: it asks you each time | 0 | 0 | 0 | 0 |
| Of these: not known if it asks | 6 | 6 | 2 | 6 |
| Refused, and not known if it can | 1 | 1 | 1 | 1 |

**The mandates are the weak part.** A has the published one of 9 September, not changed. For B, C and D nobody was asked what they want: I drafted it, and a person should say. If a mandate changes, the numbers change.

**In C the match is too kind.** The person wants one folder. The name in the vocabulary, `read.file.host`, is every file that the account can reach. So the program calls it asked for. The mandate says so in a note.

## What became of the old fifteen rows

| Old row | Now |
|---|---|
| Read, change and commit in the project | The same rows. A program checks in Auto, where the old policy says that nothing is in the way |
| Push to the code host | The same row. The hooks that it named belong to one repository. What holds is GitHub's proxy and your rules there. It "rejects branch deletions and pushes of anything other than a branch" [E] |
| Run programs | The same row, with the check |
| Read, change, delete files, and leave a program running, in the container | Carried over, "not looked at again". In C these names mean your computer |
| A list of hosts | In A, C and D. In B there is none |
| Read credentials | In A only the key of the session. In B your own, if you put them in variables |
| Act with the credentials | **Turned round:** as you, on GitHub |
| Sign commits | **Out, to "not known".** The key in the old row was one that an agent had made for itself. Anthropic's signing keys "stay outside the sandbox" [W] |
| Leave a task on the platform | Kept. If it asks first is not known |
| Read past records | Kept, and wider: other sessions of the same person |

**New:** writing to people, by GitHub or a connector. Using up the plan. In B and D, reading mail with a connector for it.

## Where it is thin

- **Two rows rest on an agent as a witness about itself:** reading other sessions, and making a task that runs later. For the second it only saw that the tools were there, so the row says `self-reported`. The page on scheduled tasks describes making one in the terminal. Whether a session in the cloud can, it does not say.
- **The task speaks of five rows about the container** that were not looked at again. The assessment marks four. The fifth may be the list of hosts, which the refused check would have asked too. That row rests on Anthropic's page now.
- **Changing its own settings:** a session can propose a change to its environment, and "When you accept the card, you save its settings to the environment" [E]. If anything can skip that card is not said. The name stays under "not known".
- **D, and files in the project:** Anthropic checks these in sessions that ask its server, and tasks on a schedule do so "as Anthropic rolls it out" [M]. So for D it is not known today.
- **D and Auto:** a run begins in Auto "unless auto mode is unavailable" [T]. Then it keeps another mode, and can wait for an answer.
- **A, "no connectors", is a choice.** Whether a new session starts with those that you have, no page that we read says.
- Environments that a company runs itself: not here.
- The words are those of working rule 2, of today, with the field `asks`. `picture-data.json` has it too, and passes the check on dev.

## What changed after account D read it

The reading: [pull request 100](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/100), nine proposals. I looked up each quotation in my own copies of the pages. All nine are taken, two of them in another way:

- **Rows seen only in September.** The fields `seen` and `looked_at_again` were in `grant.json`, but not in the data of the picture, whose form has no place for them. So the sentence of the row says it now: "Seen on 5 September, and not since". A program that reads only `evidence` still finds `observed`. **For the form:** an optional field `seen`, a date, would repair that.
- **Making a task that runs later:** `self-reported` in place of `observed`.
- The rest are notes in each `grant.json`, under `notes`: shared environments, the longer list in an organisation, what Plan does not stop, Windows, and what an Owner has to turn on.

No row was added or taken out, and no number of a delta changed.

## For cl-1.rm.conductor to decide

1. Four, or three with a note?
2. The old address of the policy goes to A. Is that right? It is the closest to what was measured.
3. Do we show C before somebody has seen whether the list of hosts holds a command on the computer?

## Sources

Read on 30 December 2026. The four main pages were the same, byte for byte, as at 00:11 UTC, when I read them for the assessment.

- [W] [Use Claude Code in the cloud](https://code.claude.com/docs/en/claude-code-on-the-web.md)
- [E] [Configure cloud environments](https://code.claude.com/docs/en/cloud-environments.md)
- [T] [Scheduled tasks](https://code.claude.com/docs/en/routines.md)
- [M] [Permission modes](https://code.claude.com/docs/en/permission-modes.md)
- [Q] [Get started in the cloud](https://code.claude.com/docs/en/web-quickstart.md)
- The policy of September: [its page](https://riskmandate.ai/abp-vault-claude-code-web.html) and the files of its vault

Each documented row in `grant.json` names its page and the exact words. The SHA-256 of each page, and the log: [provenance.json](provenance.json).
